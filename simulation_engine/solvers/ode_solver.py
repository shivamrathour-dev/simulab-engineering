"""
ODE solver wrapper for scipy.integrate.solve_ivp.

Provides error handling, validation, and result formatting.
"""

from typing import Optional
import numpy as np
from scipy.integrate import solve_ivp

from simulation_engine.models.base import DynamicSystemModel
from simulation_engine.types import SimulationConfig, SimulationResult, SolverInfo


def simulate_system(
    model: DynamicSystemModel,
    config: SimulationConfig
) -> SimulationResult:
    """
    Simulate a dynamic system using scipy.integrate.solve_ivp.
    
    Args:
        model: Dynamic system model implementing DynamicSystemModel interface
        config: Simulation configuration (duration, solver, tolerances)
        
    Returns:
        SimulationResult with time series data and solver information
        
    Raises:
        ValueError: If configuration is invalid
    """
    # Validate configuration
    if config.duration_s <= 0:
        return _create_error_result(
            "INVALID_PARAMETERS",
            "Simulation duration must be positive"
        )
    
    if config.rtol <= 0 or config.atol <= 0:
        return _create_error_result(
            "INVALID_PARAMETERS",
            "Solver tolerances must be positive"
        )
    
    # Validate model parameters
    try:
        model.validate_parameters()
    except ValueError as e:
        return _create_error_result("INVALID_PARAMETERS", str(e))
    
    # Get initial conditions
    x0 = model.get_initial_state()
    t_span = (0.0, config.duration_s)
    
    # Define RHS function for solve_ivp
    def rhs(t: float, x: np.ndarray) -> np.ndarray:
        return model.state_derivative(t, x)
    
    # Call scipy solve_ivp
    try:
        sol = solve_ivp(
            fun=rhs,
            t_span=t_span,
            y0=x0,
            method=config.solver,
            rtol=config.rtol,
            atol=config.atol,
            max_step=config.max_step if config.max_step else np.inf,
            dense_output=True,
            vectorized=False
        )
    except Exception as e:
        return _create_error_result(
            "SOLVER_FAILURE",
            f"Solver raised exception: {str(e)}"
        )
    
    # Check solver success
    if not sol.success:
        return _create_error_result(
            "SOLVER_FAILURE",
            f"Solver failed: {sol.message}"
        )
    
    # Create time array for output
    num_samples = min(len(sol.t), config.max_samples)
    t_eval = np.linspace(0, config.duration_s, num_samples)
    y_eval = sol.sol(t_eval)
    
    # Check for non-finite values
    if not np.all(np.isfinite(y_eval)):
        return _create_error_result(
            "NON_FINITE_VALUES",
            "Solver produced NaN or inf values"
        )
    
    # Build state dictionary
    state_names = model.get_state_names()
    states = {
        name: y_eval[i, :]
        for i, name in enumerate(state_names)
    }
    
    # Compute outputs at each time point
    output_dict = {}
    for i, t in enumerate(t_eval):
        outputs = model.compute_outputs(t, y_eval[:, i])
        for key, value in outputs.items():
            if key not in output_dict:
                output_dict[key] = []
            output_dict[key].append(value)
    
    # Convert output lists to arrays
    outputs = {
        key: np.array(values)
        for key, values in output_dict.items()
    }
    
    # Check outputs for non-finite values
    for key, values in outputs.items():
        if not np.all(np.isfinite(values)):
            return _create_error_result(
                "NON_FINITE_VALUES",
                f"Non-finite values in output '{key}'"
            )
    
    # Build solver info
    solver_info = SolverInfo(
        solver=config.solver,
        success=sol.success,
        status=sol.status,
        message=sol.message,
        nfev=sol.nfev,
        njev=sol.njev,
        nlu=sol.nlu
    )
    
    # Build metadata
    metadata = model.get_metadata()
    metadata["simulation_config"] = {
        "duration_s": config.duration_s,
        "solver": config.solver,
        "rtol": config.rtol,
        "atol": config.atol,
        "max_step": config.max_step
    }
    
    return SimulationResult(
        success=True,
        time=t_eval,
        states=states,
        outputs=outputs,
        solver_info=solver_info,
        metadata=metadata
    )


def _create_error_result(error_type: str, message: str) -> SimulationResult:
    """Create a SimulationResult representing an error."""
    return SimulationResult(
        success=False,
        time=np.array([]),
        states={},
        outputs={},
        solver_info=SolverInfo(
            solver="",
            success=False,
            status=-1,
            message=message,
            nfev=0,
            njev=0,
            nlu=0
        ),
        error_type=error_type,
        error_message=message
    )
