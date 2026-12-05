"""
Unit tests for DC motor state derivative calculations.

Verifies the state equations against hand-calculated values.
"""

import pytest
import numpy as np
from simulation_engine.models.dc_motor import DCMotorModel


class TestDCMotorDerivatives:
    """Test state derivative computation."""
    
    def test_zero_input_zero_load_zero_state(self):
        """With zero everything, derivatives should be zero."""
        model = DCMotorModel(
            R=1.0, L=0.5, J=0.01, b=0.1, Kt=0.01, Ke=0.01,
            i0=0.0, omega0=0.0,
            voltage_fn=lambda t: 0.0,
            load_torque_fn=lambda t: 0.0
        )
        x = np.array([0.0, 0.0])
        x_dot = model.state_derivative(0.0, x)
        
        assert abs(x_dot[0]) < 1e-10  # di/dt = 0
        assert abs(x_dot[1]) < 1e-10  # dω/dt = 0
    
    def test_derivative_dimensions(self):
        """Derivative should have same dimension as state."""
        model = DCMotorModel(R=1.0, L=0.5, J=0.01, b=0.1, Kt=0.01, Ke=0.01)
        x = np.array([1.0, 10.0])
        x_dot = model.state_derivative(0.0, x)
        
        assert len(x_dot) == 2
        assert x_dot.dtype == np.float64
    
    def test_electrical_derivative_manual_calculation(self):
        """
        Test di/dt calculation against hand-calculated value.
        
        Given:
            R = 1.0 Ω, L = 0.5 H, Ke = 0.01 V·s/rad
            i = 2.0 A, ω = 50.0 rad/s, V = 12.0 V
        
        Expected:
            di/dt = (V - R*i - Ke*ω) / L
                  = (12.0 - 1.0*2.0 - 0.01*50.0) / 0.5
                  = (12.0 - 2.0 - 0.5) / 0.5
                  = 9.5 / 0.5
                  = 19.0 A/s
        """
        model = DCMotorModel(
            R=1.0, L=0.5, J=0.01, b=0.1, Kt=0.01, Ke=0.01,
            voltage_fn=lambda t: 12.0,
            load_torque_fn=lambda t: 0.0
        )
        x = np.array([2.0, 50.0])
        x_dot = model.state_derivative(0.0, x)
        
        expected_di_dt = 19.0
        assert abs(x_dot[0] - expected_di_dt) < 1e-10
    
    def test_mechanical_derivative_manual_calculation(self):
        """
        Test dω/dt calculation against hand-calculated value.
        
        Given:
            Kt = 0.01 N·m/A, J = 0.01 kg·m², b = 0.1 N·m·s/rad
            i = 5.0 A, ω = 10.0 rad/s, τ_load = 0.02 N·m
        
        Expected:
            dω/dt = (Kt*i - b*ω - τ_load) / J
                  = (0.01*5.0 - 0.1*10.0 - 0.02) / 0.01
                  = (0.05 - 1.0 - 0.02) / 0.01
                  = -0.97 / 0.01
                  = -97.0 rad/s²
        """
        model = DCMotorModel(
            R=1.0, L=0.5, J=0.01, b=0.1, Kt=0.01, Ke=0.01,
            voltage_fn=lambda t: 0.0,
            load_torque_fn=lambda t: 0.02
        )
        x = np.array([5.0, 10.0])
        x_dot = model.state_derivative(0.0, x)
        
        expected_domega_dt = -97.0
        assert abs(x_dot[1] - expected_domega_dt) < 1e-10
    
    def test_full_derivative_with_nonzero_inputs(self):
        """
        Test both derivatives together with non-zero voltage and load.
        
        Given:
            R = 2.0 Ω, L = 1.0 H, J = 0.02 kg·m², b = 0.2 N·m·s/rad
            Kt = Ke = 0.02 N·m/A
            i = 3.0 A, ω = 25.0 rad/s
            V = 15.0 V, τ_load = 0.03 N·m
        
        Expected:
            di/dt = (15.0 - 2.0*3.0 - 0.02*25.0) / 1.0
                  = (15.0 - 6.0 - 0.5) / 1.0
                  = 8.5 A/s
            
            dω/dt = (0.02*3.0 - 0.2*25.0 - 0.03) / 0.02
                  = (0.06 - 5.0 - 0.03) / 0.02
                  = -4.97 / 0.02
                  = -248.5 rad/s²
        """
        model = DCMotorModel(
            R=2.0, L=1.0, J=0.02, b=0.2, Kt=0.02, Ke=0.02,
            voltage_fn=lambda t: 15.0,
            load_torque_fn=lambda t: 0.03
        )
        x = np.array([3.0, 25.0])
        x_dot = model.state_derivative(0.0, x)
        
        expected_di_dt = 8.5
        expected_domega_dt = -248.5
        
        assert abs(x_dot[0] - expected_di_dt) < 1e-10
        assert abs(x_dot[1] - expected_domega_dt) < 1e-9  # Slightly larger tolerance
    
    def test_time_varying_voltage(self):
        """Test that voltage function is evaluated at correct time."""
        def step_voltage(t):
            return 12.0 if t >= 0.1 else 0.0
        
        model = DCMotorModel(
            R=1.0, L=0.5, J=0.01, b=0.1, Kt=0.01, Ke=0.01,
            voltage_fn=step_voltage,
            load_torque_fn=lambda t: 0.0
        )
        x = np.array([0.0, 0.0])
        
        # Before step (t=0.05)
        x_dot_before = model.state_derivative(0.05, x)
        assert abs(x_dot_before[0]) < 1e-10
        
        # After step (t=0.15)
        x_dot_after = model.state_derivative(0.15, x)
        expected_di_dt = 12.0 / 0.5  # V/L = 24.0
        assert abs(x_dot_after[0] - expected_di_dt) < 1e-10
    
    def test_derivative_finiteness(self):
        """Derivatives should always be finite for valid inputs."""
        model = DCMotorModel(R=1.0, L=0.5, J=0.01, b=0.1, Kt=0.01, Ke=0.01)
        
        # Test several random states
        np.random.seed(42)
        for _ in range(10):
            i = np.random.uniform(-10, 10)
            omega = np.random.uniform(-100, 100)
            x = np.array([i, omega])
            x_dot = model.state_derivative(0.0, x)
            
            assert np.all(np.isfinite(x_dot))
