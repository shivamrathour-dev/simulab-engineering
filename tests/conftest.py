"""
Shared pytest fixtures for all tests.
"""

import sys
from pathlib import Path

# Add parent directory to Python path so tests can import simulation_engine and app
root_dir = Path(__file__).parent.parent
sys.path.insert(0, str(root_dir))
sys.path.insert(0, str(root_dir / "backend"))

import pytest


@pytest.fixture
def sample_duration() -> float:
    """Typical simulation duration for tests."""
    return 1.0


@pytest.fixture
def default_rtol() -> float:
    """Default relative tolerance for tests."""
    return 1e-6


@pytest.fixture
def default_atol() -> float:
    """Default absolute tolerance for tests."""
    return 1e-9
