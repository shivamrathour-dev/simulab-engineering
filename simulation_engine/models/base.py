"""
Abstract base class for dynamic system models.

All simulation models must implement this interface.
"""

from abc import ABC, abstractmethod
from typing import Callable, Dict, Any
import numpy as np
from numpy.typing import NDArray


class DynamicSystemModel(ABC):
    """
    Abstract base class for continuous-time dynamic system models.
    
    A model defines the state-space representation:
        dx/dt = f(t, x, u)
        y = g(t, x, u)
    
    where:
        x: state vector
        u: input vector
        y: output vector
    """
    
    @abstractmethod
    def get_state_dimension(self) -> int:
        """Return the number of state variables."""
        pass
    
    @abstractmethod
    def get_initial_state(self) -> NDArray[np.float64]:
        """Return the initial state vector."""
        pass
    
    @abstractmethod
    def state_derivative(
        self, 
        t: float, 
        x: NDArray[np.float64]
    ) -> NDArray[np.float64]:
        """
        Compute state derivatives dx/dt = f(t, x, u).
        
        Args:
            t: Current time (seconds)
            x: State vector
            
        Returns:
            State derivative vector dx/dt
        """
        pass
    
    @abstractmethod
    def compute_outputs(
        self, 
        t: float, 
        x: NDArray[np.float64]
    ) -> Dict[str, float]:
        """
        Compute output variables y = g(t, x, u).
        
        Args:
            t: Current time (seconds)
            x: State vector
            
        Returns:
            Dictionary mapping output names to values
        """
        pass
    
    @abstractmethod
    def get_state_names(self) -> list[str]:
        """Return list of state variable names."""
        pass
    
    @abstractmethod
    def validate_parameters(self) -> None:
        """
        Validate model parameters.
        
        Raises:
            ValueError: If parameters are invalid
        """
        pass
    
    @abstractmethod
    def get_metadata(self) -> Dict[str, Any]:
        """
        Return model metadata (type, version, parameters).
        
        Returns:
            Dictionary with model information
        """
        pass
