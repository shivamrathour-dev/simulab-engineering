"""
Numerical validation: DC motor zero-load steady-state test.

Test that with constant voltage and zero load, the motor reaches
the analytical steady-state speed.
"""

import pytest
import numpy as np
from simulation_engine.models.dc_motor import DCMotorModel
from simulation_engine.solvers.ode_solver import simulate_system
from simulation_engine.types import SimulationConfig


class TestDCMotorZeroLoadSteadyState:
    """Test steady-state behavior with zero load torque."""
    
    def test_steady_state_matches_analytical(self):
        """
        With constant voltage and zero load, verify that the final
        angular speed matches the analytical steady-state value.
        
        Analytical steady state (zero load):
            ω_ss = (Kt·V) / (Kt·Ke + R·b)
            i_ss = (b·V) / (Kt·Ke + R·b)
        """
        # Parameters
        R, L = 1.0, 0.5
        J, b = 0.01, 0.1
        Kt, Ke = 0.01, 0.01
        V = 12.0  # Constant voltage
        
        model = DCMotorModel(
            R=R, L=L, J=J, b=b, Kt=Kt, Ke=Ke,
            i0=0.0, omega0=0.0,
            voltage_fn=lambda t: V,
            load_torque_fn=lambda t: 0.0
        )
        
        # Compute analytical steady state
        ss = model.compute_steady_state(V, 0.0)
        omega_ss_analytical = ss["angular_speed_rad_s"]
        i_ss_analytical = ss["current_A"]
        
        # Simulate for sufficient time to reach steady state
        config = SimulationConfig(
            duration_s=10.0,
            solver="RK45",
            rtol=1e-8,
            atol=1e-10
        )
        
        result = simulate_system(model, config)
        
        assert result.success, f"Simulation failed: {result.error_message}"
        
        # Extract final values
        i_final = result.states["current_A"][-1]
        omega_final = result.states["angular_speed_rad_s"][-1]
        
        # Compare with analytical steady state (1% tolerance)
        rel_error_omega = abs(omega_final - omega_ss_analytical) / omega_ss_analytical
        rel_error_i = abs(i_final - i_ss_analytical) / i_ss_analytical
        
        assert rel_error_omega < 0.01, (
            f"Angular speed mismatch: numerical={omega_final:.6f}, "
            f"analytical={omega_ss_analytical:.6f}, error={rel_error_omega*100:.2f}%"
        )
        assert rel_error_i < 0.01, (
            f"Current mismatch: numerical={i_final:.6f}, "
            f"analytical={i_ss_analytical:.6f}, error={rel_error_i*100:.2f}%"
        )
    
    def test_steady_state_different_voltage(self):
        """Test steady state with different voltage level."""
        R, L = 2.0, 1.0
        J, b = 0.02, 0.2
        Kt, Ke = 0.02, 0.02
        V = 24.0
        
        model = DCMotorModel(
            R=R, L=L, J=J, b=b, Kt=Kt, Ke=Ke,
            i0=0.0, omega0=0.0,
            voltage_fn=lambda t: V,
            load_torque_fn=lambda t: 0.0
        )
        
        ss = model.compute_steady_state(V, 0.0)
        omega_ss_analytical = ss["angular_speed_rad_s"]
        i_ss_analytical = ss["current_A"]
        
        config = SimulationConfig(
            duration_s=10.0,
            solver="RK45",
            rtol=1e-8,
            atol=1e-10
        )
        
        result = simulate_system(model, config)
        assert result.success
        
        i_final = result.states["current_A"][-1]
        omega_final = result.states["angular_speed_rad_s"][-1]
        
        rel_error_omega = abs(omega_final - omega_ss_analytical) / omega_ss_analytical
        rel_error_i = abs(i_final - i_ss_analytical) / i_ss_analytical
        
        assert rel_error_omega < 0.01
        assert rel_error_i < 0.01
    
    def test_steady_state_small_motor(self):
        """Test steady state for a small hobby motor."""
        R, L = 0.5, 0.2
        J, b = 0.005, 0.05
        Kt, Ke = 0.015, 0.015
        V = 6.0
        
        model = DCMotorModel(
            R=R, L=L, J=J, b=b, Kt=Kt, Ke=Ke,
            i0=0.0, omega0=0.0,
            voltage_fn=lambda t: V,
            load_torque_fn=lambda t: 0.0
        )
        
        ss = model.compute_steady_state(V, 0.0)
        omega_ss_analytical = ss["angular_speed_rad_s"]
        i_ss_analytical = ss["current_A"]
        
        config = SimulationConfig(
            duration_s=5.0,
            solver="RK45",
            rtol=1e-8,
            atol=1e-10
        )
        
        result = simulate_system(model, config)
        assert result.success
        
        i_final = result.states["current_A"][-1]
        omega_final = result.states["angular_speed_rad_s"][-1]
        
        rel_error_omega = abs(omega_final - omega_ss_analytical) / omega_ss_analytical
        rel_error_i = abs(i_final - i_ss_analytical) / i_ss_analytical
        
        assert rel_error_omega < 0.01
        assert rel_error_i < 0.01
    
    def test_rpm_output_at_steady_state(self):
        """Verify RPM output matches expected conversion."""
        R, L = 1.0, 0.5
        J, b = 0.01, 0.1
        Kt, Ke = 0.01, 0.01
        V = 12.0
        
        model = DCMotorModel(
            R=R, L=L, J=J, b=b, Kt=Kt, Ke=Ke,
            voltage_fn=lambda t: V,
            load_torque_fn=lambda t: 0.0
        )
        
        ss = model.compute_steady_state(V, 0.0)
        rpm_ss_analytical = ss["angular_speed_rpm"]
        
        config = SimulationConfig(
            duration_s=10.0,
            solver="RK45",
            rtol=1e-8,
            atol=1e-10
        )
        
        result = simulate_system(model, config)
        assert result.success
        
        rpm_final = result.outputs["angular_speed_rpm"][-1]
        
        rel_error = abs(rpm_final - rpm_ss_analytical) / rpm_ss_analytical
        assert rel_error < 0.01
