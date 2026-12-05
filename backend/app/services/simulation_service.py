"""
Simulation service layer.

Orchestrates model creation, solver execution, and result formatting.
Acts as adapter between FastAPI and simulation engine.
"""

from datetime import datetime
from typing import Dict, Any

from simulation_engine.models.dc_motor import DCMotorModel
from simulation_engine.solvers.ode_solver import simulate_system
from simulation_engine.types import SimulationConfig

from app.schemas.simulation import (
    DCMotorSimulationRequest,
    SimulationResponse,
    ErrorResponse,
    SolverInfoResponse,
    SimulationMetadata,
    ErrorDetail
)


def simulate_dc_motor_open_loop(request: DCMotorSimulationRequest) -> SimulationResponse | ErrorResponse:
    """
    Execute DC motor open-loop simulation.
    
    Args:
        request: Validated simulation request
        
    Returns:
        SimulationResponse on success, ErrorResponse on failure
    """
    try:
        # Create input functions
        voltage_fn = _create_voltage_function(request.input_voltage)
        load_torque_fn = _create_load_torque_function(request.load_torque)
        
        # Create DC motor model
        model = DCMotorModel(
            R=request.parameters.R,
            L=request.parameters.L,
            J=request.parameters.J,
            b=request.parameters.b,
            Kt=request.parameters.Kt,
            Ke=request.parameters.Ke,
            i0=request.initial_conditions.current_A,
            omega0=request.initial_conditions.angular_speed_rad_s,
            voltage_fn=voltage_fn,
            load_torque_fn=load_torque_fn
        )
        
        # Create simulation configuration
        config = SimulationConfig(
            duration_s=request.simulation_config.duration_s,
            solver=request.simulation_config.solver,
            rtol=request.simulation_config.rtol,
            atol=request.simulation_config.atol,
            max_step=request.simulation_config.max_step,
            max_samples=request.simulation_config.max_samples
        )
        
        # Run simulation
        result = simulate_system(model, config)
        
        # Check for simulation failure
        if not result.success:
            return ErrorResponse(
                error=ErrorDetail(
                    type=result.error_type,  # type: ignore
                    message=result.error_message or "Simulation failed",
                    details={}
                )
            )
        
        # Build successful response
        solver_info = SolverInfoResponse(
            solver=result.solver_info.solver,
            success=result.solver_info.success,
            status=result.solver_info.status,
            message=result.solver_info.message,
            nfev=result.solver_info.nfev,
            njev=result.solver_info.njev,
            nlu=result.solver_info.nlu
        )
        
        metadata = SimulationMetadata(
            model_type=result.metadata["model_type"],
            model_version=result.metadata["model_version"],
            parameters=result.metadata["parameters"],
            initial_conditions=result.metadata["initial_conditions"],
            simulation_config=result.metadata["simulation_config"],
            timestamp=datetime.utcnow().isoformat() + "Z"
        )
        
        # Convert NumPy arrays to Python lists for JSON serialization
        time_list = result.time.tolist()
        states_dict = {key: values.tolist() for key, values in result.states.items()}
        outputs_dict = {key: values.tolist() for key, values in result.outputs.items()}
        
        return SimulationResponse(
            success=True,
            time=time_list,
            states=states_dict,
            outputs=outputs_dict,
            solver_info=solver_info,
            metadata=metadata
        )
        
    except ValueError as e:
        # Parameter validation error
        return ErrorResponse(
            error=ErrorDetail(
                type="INVALID_PARAMETERS",
                message=str(e),
                details={}
            )
        )
    except Exception as e:
        # Unexpected error
        return ErrorResponse(
            error=ErrorDetail(
                type="SOLVER_FAILURE",
                message=f"Unexpected error: {str(e)}",
                details={}
            )
        )


def _create_voltage_function(voltage_config):
    """Create voltage input function from configuration."""
    if voltage_config.type == "constant":
        return lambda t: voltage_config.amplitude
    elif voltage_config.type == "step":
        def step_voltage(t):
            return voltage_config.amplitude if t >= voltage_config.start_time else 0.0
        return step_voltage
    else:
        raise ValueError(f"Unknown voltage type: {voltage_config.type}")


def _create_load_torque_function(load_config):
    """Create load torque function from configuration."""
    if load_config.type == "constant":
        return lambda t: load_config.value
    else:
        raise ValueError(f"Unknown load torque type: {load_config.type}")
