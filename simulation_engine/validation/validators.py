"""
Parameter validation utilities for simulation engine.

Provides common validation functions for physical parameters.
"""

from typing import Union


def validate_positive(value: Union[int, float], name: str) -> None:
    """
    Validate that a parameter is positive.
    
    Args:
        value: Parameter value to validate
        name: Parameter name (for error message)
        
    Raises:
        ValueError: If value is not positive
    """
    if value <= 0:
        raise ValueError(f"{name} must be positive, got {value}")


def validate_range(
    value: Union[int, float],
    name: str,
    min_val: Union[int, float],
    max_val: Union[int, float]
) -> None:
    """
    Validate that a parameter is within a specified range.
    
    Args:
        value: Parameter value to validate
        name: Parameter name (for error message)
        min_val: Minimum allowed value (inclusive)
        max_val: Maximum allowed value (inclusive)
        
    Raises:
        ValueError: If value is outside the range
    """
    if value < min_val or value > max_val:
        raise ValueError(
            f"{name} must be in range [{min_val}, {max_val}], got {value}"
        )


def validate_non_zero(value: Union[int, float], name: str) -> None:
    """
    Validate that a parameter is non-zero.
    
    Args:
        value: Parameter value to validate
        name: Parameter name (for error message)
        
    Raises:
        ValueError: If value is zero
    """
    if value == 0:
        raise ValueError(f"{name} cannot be zero")
