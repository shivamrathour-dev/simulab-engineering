"""
Placeholder test to verify pytest is working.

This test will be replaced with actual unit tests in Phase 1.
"""

import numpy as np


def test_pytest_working():
    """Verify pytest is configured correctly."""
    assert True


def test_numpy_available():
    """Verify NumPy is available."""
    arr = np.array([1, 2, 3])
    assert arr.shape == (3,)


def test_basic_math():
    """Verify basic numerical operations."""
    result = np.sum([1, 2, 3, 4, 5])
    assert result == 15
