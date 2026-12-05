"""
Numerical validation: DC motor zero-input decay test.

Test that with zero voltage and zero load, the system decays to rest
from non-zero initial conditions.
"""

import pytest
import numpy as np
from simulation_engine.models.dc_motor import DCMotorModel
from simulation_engine.solvers.ode_solver import simulate_system
from simulation_engine.types import SimulationConfig


class TestDCMotorZeroInputDecay:
    """Test zero-input natural response (decay to rest)."""
    
    def test_decay_from_nonzero_current(self):
        """
        With zero voltage and zero load, non-zero initial current
        should decay to zero.
        """
        # Parameters
        model = DCMotorModel(
            R=1.0, L=0.5, J=0.01, b=0.1, Kt=0.01, Ke=0.01,
            i0=1.0,  # Initial current: 1.0 A
            omega0=0.0,
            voltage_fn=lambda t: 0.0,
            load_torque_fn=lambda t: 0.0
        )
        
        # Simulate for 5 seconds
        config = SimulationConfig(
            duration_s=5.0,
            solver="RK45",
            rtol=1e-8,
            atol=1e-10
        )
        
        result = simulate_system(model, config)
        
        # Check simulation success
        assert result.success, f"Simulation failed: {result.error_message}"
        
        # Extract final current and angular speed
        i_final = result.states["current_A"][-1]
        omega_final = result.states["angular_speed_rad_s"][-1]
        
        # Both should be very close to zero
        assert abs(i_final) < 1e-3, f"Current did not decay to zero: {i_final}"
        assert abs(omega_final) < 1e-3, f"Angular speed did not decay to zero: {omega_final}"
    
    def test_decay_from_nonzero_speed(self):
        """
        With zero voltage and zero load, non-zero initial angular speed
        should decay to zero.
        """
        model = DCMotorModel(
            R=1.0, L=0.5, J=0.01, b=0.1, Kt=0.01, Ke=0.01,
            i0=0.0,
            omega0=10.0,  # Initial speed: 10 rad/s
            voltage_fn=lambda t: 0.0,
            load_torque_fn=lambda t: 0.0
        )
        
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
        
        # Back-EMF will induce current initially, but both should decay
        assert abs(i_final) < 1e-3
        assert abs(omega_final) < 1e-3
    
    def test_decay_from_both_nonzero(self):
        """
        Test decay from both non-zero current and angular speed.
        """
        model = DCMotorModel(
            R=1.0, L=0.5, J=0.01, b=0.1, Kt=0.01, Ke=0.01,
            i0=1.5,      # 1.5 A
            omega0=20.0,  # 20 rad/s
            voltage_fn=lambda t: 0.0,
            load_torque_fn=lambda t: 0.0
        )
        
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
        
        assert abs(i_final) < 1e-3
        assert abs(omega_final) < 1e-3
    
    def test_monotonic_energy_decay(self):
        """
        Energy should decay monotonically (no oscillation into growing amplitude).
        """
        model = DCMotorModel(
            R=1.0, L=0.5, J=0.01, b=0.1, Kt=0.01, Ke=0.01,
            i0=2.0,
            omega0=15.0,
            voltage_fn=lambda t: 0.0,
            load_torque_fn=lambda t: 0.0
        )
        
        config = SimulationConfig(
            duration_s=5.0,
            solver="RK45",
            rtol=1e-8,
            atol=1e-10,
            max_samples=1000
        )
        
        result = simulate_system(model, config)
        
        assert result.success
        
        # Compute energy at each time step: E = 0.5*L*i² + 0.5*J*ω²
        i = result.states["current_A"]
        omega = result.states["angular_speed_rad_s"]
        energy = 0.5 * model.L * i**2 + 0.5 * model.J * omega**2
        
        # Energy should be non-increasing (allowing small numerical noise)
        for k in range(1, len(energy)):
            # Allow tiny increases due to numerical error
            assert energy[k] <= energy[k-1] + 1e-8, (
                f"Energy increased at step {k}: {energy[k-1]} -> {energy[k]}"
            )
