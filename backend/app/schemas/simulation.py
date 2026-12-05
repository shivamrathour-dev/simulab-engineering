"""
Pydantic schemas for simulation API.

Request and response models with validation rules.
"""

from typing import Dict, List, Optional, Literal
from pydantic import BaseModel, Field, field_validator
from datetime import datetime


# =======================
# Request Schemas
# =======================

class DCMotorParameters(BaseModel):
    """
    DC motor physical parameters.
    
    All parameters must be positive.
    """
    R: float = Field(
        ...,
        gt=0.0,
        le=100.0,
        description="Armature resistance (Ω)",
        json_schema_extra={"units": "Ω"}
    )
    L: float = Field(
        ...,
        gt=0.0,
        le=10.0,
        description="Armature inductance (H)",
        json_schema_extra={"units": "H"}
    )
    J: float = Field(
        ...,
        gt=0.0,
        le=1.0,
        description="Rotor inertia (kg·m²)",
        json_schema_extra={"units": "kg·m²"}
    )
    b: float = Field(
        ...,
        gt=0.0,
        le=10.0,
        description="Viscous friction coefficient (N·m·s/rad)",
        json_schema_extra={"units": "N·m·s/rad"}
    )
    Kt: float = Field(
        ...,
        gt=0.0,
        le=1.0,
        description="Torque constant (N·m/A)",
        json_schema_extra={"units": "N·m/A"}
    )
    Ke: float = Field(
        ...,
        gt=0.0,
        le=1.0,
        description="Back-EMF constant (V·s/rad)",
        json_schema_extra={"units": "V·s/rad"}
    )


class InitialConditions(BaseModel):
    """Initial state of the motor."""
    current_A: float = Field(
        default=0.0,
        ge=-100.0,
        le=100.0,
        description="Initial armature current (A)",
        json_schema_extra={"units": "A"}
    )
    angular_speed_rad_s: float = Field(
        default=0.0,
        ge=-1000.0,
        le=1000.0,
        description="Initial angular speed (rad/s)",
        json_schema_extra={"units": "rad/s"}
    )


class InputVoltage(BaseModel):
    """Input voltage configuration."""
    type: Literal["step", "constant"] = Field(
        default="step",
        description="Voltage input type"
    )
    amplitude: float = Field(
        ...,
        ge=-100.0,
        le=100.0,
        description="Voltage amplitude (V)",
        json_schema_extra={"units": "V"}
    )
    start_time: float = Field(
        default=0.0,
        ge=0.0,
        description="Start time for step input (s)",
        json_schema_extra={"units": "s"}
    )


class LoadTorque(BaseModel):
    """Load torque configuration."""
    type: Literal["constant"] = Field(
        default="constant",
        description="Load torque type"
    )
    value: float = Field(
        default=0.0,
        ge=-10.0,
        le=10.0,
        description="Load torque value (N·m)",
        json_schema_extra={"units": "N·m"}
    )


class SimulationConfigRequest(BaseModel):
    """Simulation configuration parameters."""
    duration_s: float = Field(
        ...,
        gt=0.001,
        le=60.0,
        description="Simulation duration (s)",
        json_schema_extra={"units": "s"}
    )
    max_samples: int = Field(
        default=10000,
        ge=100,
        le=100000,
        description="Maximum number of output samples"
    )
    solver: Literal["RK45", "RK23", "DOP853", "BDF"] = Field(
        default="RK45",
        description="ODE solver method"
    )
    rtol: float = Field(
        default=1e-6,
        ge=1e-12,
        le=1e-3,
        description="Relative tolerance"
    )
    atol: float = Field(
        default=1e-9,
        ge=1e-15,
        le=1e-6,
        description="Absolute tolerance"
    )
    max_step: Optional[float] = Field(
        default=None,
        gt=0.0,
        description="Maximum step size (s)"
    )


class DCMotorSimulationRequest(BaseModel):
    """Complete request for DC motor open-loop simulation."""
    parameters: DCMotorParameters
    initial_conditions: InitialConditions = Field(default_factory=InitialConditions)
    input_voltage: InputVoltage
    load_torque: LoadTorque = Field(default_factory=LoadTorque)
    simulation_config: SimulationConfigRequest


# =======================
# Response Schemas
# =======================

class SolverInfoResponse(BaseModel):
    """Information returned by ODE solver."""
    solver: str
    success: bool
    status: int
    message: str
    nfev: int = Field(description="Number of function evaluations")
    njev: int = Field(description="Number of Jacobian evaluations")
    nlu: int = Field(description="Number of LU decompositions")


class SimulationMetadata(BaseModel):
    """Metadata about the simulation."""
    model_type: str
    model_version: str
    parameters: Dict
    initial_conditions: Dict
    simulation_config: Dict
    timestamp: str


class SimulationResponse(BaseModel):
    """Successful simulation response."""
    success: bool = Field(default=True)
    time: List[float] = Field(description="Time array (s)")
    states: Dict[str, List[float]] = Field(
        description="State variables: current_A, angular_speed_rad_s"
    )
    outputs: Dict[str, List[float]] = Field(
        description="Computed outputs: torque, back_emf, rpm, etc."
    )
    solver_info: SolverInfoResponse
    metadata: SimulationMetadata


class ErrorDetail(BaseModel):
    """Detailed error information."""
    type: Literal[
        "INVALID_PARAMETERS",
        "SOLVER_FAILURE",
        "NON_FINITE_VALUES",
        "COMPUTATION_LIMIT_EXCEEDED"
    ]
    message: str
    details: Optional[Dict] = None


class ErrorResponse(BaseModel):
    """Error response."""
    success: bool = Field(default=False)
    error: ErrorDetail
