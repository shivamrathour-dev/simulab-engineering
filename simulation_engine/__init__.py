"""
SimuLab Simulation Engine

Independent numerical simulation package for dynamic system analysis.
No web framework dependencies - pure Python with NumPy/SciPy.
"""

__version__ = "0.1.0"

from simulation_engine.models.base import DynamicSystemModel
from simulation_engine.types import (
    SimulationConfig,
    SimulationResult,
    SolverInfo,
)

__all__ = [
    "DynamicSystemModel",
    "SimulationConfig",
    "SimulationResult",
    "SolverInfo",
]
