"""
Shared type definitions for simulation engine.

Type-annotated dataclasses for parameters, configurations, and results.
"""

from dataclasses import dataclass, field
from typing import Dict, Optional, Any
import numpy as np
from numpy.typing import NDArray


@dataclass
class SimulationConfig:
    """Configuration for ODE solver."""
    
    duration_s: float
    solver: str = "RK45"
    rtol: float = 1e-6
    atol: float = 1e-9
    max_step: Optional[float] = None
    max_samples: int = 10000


@dataclass
class SolverInfo:
    """Information returned by ODE solver."""
    
    solver: str
    success: bool
    status: int
    message: str
    nfev: int  # Number of function evaluations
    njev: int  # Number of Jacobian evaluations
    nlu: int   # Number of LU decompositions


@dataclass
class SimulationResult:
    """Complete simulation result with metadata."""
    
    success: bool
    time: NDArray[np.float64]
    states: Dict[str, NDArray[np.float64]]
    outputs: Dict[str, NDArray[np.float64]]
    solver_info: SolverInfo
    metadata: Dict[str, Any] = field(default_factory=dict)
    error_message: Optional[str] = None
    error_type: Optional[str] = None
