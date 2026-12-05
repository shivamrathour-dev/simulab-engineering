"""
Numerical validation: DC motor non-zero load steady-state test.

Test that with constant voltage and constant load torque, the motor
reaches the analytical steady-state speed.
"""

import pytest
import numpy as np
from simulation_engine.models.dc_motor import DCMotorModel
from simulation_engine.solvers.ode_solver import simulate_system
from simulation_engine.types import SimulationConfig


class TestDCMotorNonZeroLoadSteadyState:
    """Test steady-state behavior with load torque."""
    
    def test_steady_state_with_load(self):
        """
        With constant voltage and constant load torque, verify that
        the final state matches the analytical steady-state value.
        
        Analytical steady state (non-zero load):
            ω_ss = (Kt·V - R·τ_load) / (Kt·Ke + R·b)
            i_ss = (b·V + Ke·τ_load) / (Kt·Ke + R·b)
        """
        R, L = 1.0, 0.5
        J, b = 0.01, 0.1
        Kt, Ke = 0.01, 0.01
        V = 12.0
        tau_load = 0.005  # 5 mN·m load torque
        
        model = DCMotorModel(
            R=R, L=L, J=J, b=b, Kt=Kt, Ke=Ke,
            i0=0.0, omega0=0.0,
            voltage_fn=lambda t: V,
            load_torque_fn=lambda t: tau_load
        )
        
        # Compute analytical steady state
        ss = model.compute_steady_state(V, tau_load)
        omega_ss_analytical = ss["angular_speed_rad_s"]
        i_ss_analytical = ss["current_A"]
        
        config = SimulationConfig(
            duration_s=10.0,
            solver="RK45",
            rtol=1e-8,
            atol=1e-10
        )
        
        result = simulate_system(model, config)
        
        assert result.success, f"Simulation failed: {result.error_message}"
        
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
    
    def test_steady_state_larger_load(self):
        """Test with a larger load torque."""
        R, L = 2.0, 1.0
        J, b = 0.02, 0.2
        Kt, Ke = 0.02, 0.02
        V = 24.0
        tau_load = 0.02  # 20 mN·m
        
        model = DCMotorModel(
            R=R, L=L, J=J, b=b, Kt=Kt, Ke=Ke,
            i0=0.0, omega0=0.0,
            voltage_fn=lambda t: V,
            load_torque_fn=lambda t: tau_load
        )
        
        ss = model.compute_steady_state(V, tau_load)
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
    
    def test_speed_decreases_with_load(self):
        """
        Verify that increasing load torque decreases steady-state speed.
        """
        R, L = 1.0, 0.5
        J, b = 0.01, 0.1
        Kt, Ke = 0.01, 0.01
        V = 12.0
        
        # Test three load levels
        loads = [0.0, 0.003, 0.006]
        speeds = []
        
        for tau_load in loads:
            model = DCMotorModel(
                R=R, L=L, J=J, b=b, Kt=Kt, Ke=Ke,
                voltage_fn=lambda t: V,
                load_torque_fn=lambda t: tau_load
            )
            
            config = SimulationConfig(
                duration_s=10.0,
                solver="RK45",
                rtol=1e-8,
                atol=1e-10
            )
            
            result = simulate_system(model, config)
            assert result.success
            
            omega_final = result.states["angular_speed_rad_s"][-1]
            speeds.append(omega_final)
        
        # Speed should decrease with increasing load
        assert speeds[1] < speeds[0], "Speed should decrease with load"
        assert speeds[2] < speeds[1], "Speed should continue to decrease with higher load"
    
    def test_current_increases_with_load(self):
        """
        Verify that increasing load torque increases steady-state current.
        """
        R, L = 1.0, 0.5
        J, b = 0.01, 0.1
        Kt, Ke = 0.01, 0.01
        V = 12.0
        
        loads = [0.0, 0.003, 0.006]
        currents = []
        
        for tau_load in loads:
            model = DCMotorModel(
                R=R, L=L, J=J, b=b, Kt=Kt, Ke=Ke,
                voltage_fn=lambda t: V,
                load_torque_fn=lambda t: tau_load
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
            currents.append(i_final)
        
        # Current should increase with increasing load
        assert currents[1] > currents[0], "Current should increase with load"
        assert currents[2] > currents[1], "Current should continue to increase with higher load"
    
    def test_time_varying_load_reaches_new_steady_state(self):
        """
        Test that after a step change in load, the motor reaches
        the new analytical steady state.
        """
        R, L = 1.0, 0.5
        J, b = 0.01, 0.1
        Kt, Ke = 0.01, 0.01
        V = 12.0
        tau_load_initial = 0.002
        tau_load_final = 0.008
        
        def step_load(t):
            return tau_load_final if t >= 5.0 else tau_load_initial
        
        model = DCMotorModel(
            R=R, L=L, J=J, b=b, Kt=Kt, Ke=Ke,
            voltage_fn=lambda t: V,
            load_torque_fn=step_load
        )
        
        # Compute steady state for final load
        ss_final = model.compute_steady_state(V, tau_load_final)
        omega_ss_final = ss_final["angular_speed_rad_s"]
        
        config = SimulationConfig(
            duration_s=15.0,  # Long enough to reach new steady state
            solver="RK45",
            rtol=1e-8,
            atol=1e-10
        )
        
        result = simulate_system(model, config)
        assert result.success
        
        omega_final = result.states["angular_speed_rad_s"][-1]
        
        rel_error = abs(omega_final - omega_ss_final) / omega_ss_final
        assert rel_error < 0.01


class TestLoadTorqueValidation:
    """Test that small and zero load torque values are accepted."""
    
    def test_zero_load_torque_accepted(self):
        """Zero load torque should be accepted and produce valid results."""
        R, L = 1.0, 0.5
        J, b = 0.01, 0.1
        Kt, Ke = 0.01, 0.01
        V = 12.0
        tau_load = 0.0  # Zero load
        
        model = DCMotorModel(
            R=R, L=L, J=J, b=b, Kt=Kt, Ke=Ke,
            voltage_fn=lambda t: V,
            load_torque_fn=lambda t: tau_load
        )
        
        config = SimulationConfig(
            duration_s=5.0,
            solver="RK45",
            rtol=1e-8,
            atol=1e-10
        )
        
        result = simulate_system(model, config)
        
        assert result.success
        assert len(result.time) > 0
        assert all(np.isfinite(result.states["current_A"]))
        assert all(np.isfinite(result.states["angular_speed_rad_s"]))
    
    def test_very_small_load_torque_accepted(self):
        """Very small load torque (0.0003 N·m) should be accepted."""
        R, L = 1.0, 0.5
        J, b = 0.01, 0.1
        Kt, Ke = 0.01, 0.01
        V = 12.0
        tau_load = 0.0003  # Very small load
        
        model = DCMotorModel(
            R=R, L=L, J=J, b=b, Kt=Kt, Ke=Ke,
            voltage_fn=lambda t: V,
            load_torque_fn=lambda t: tau_load
        )
        
        config = SimulationConfig(
            duration_s=5.0,
            solver="RK45",
            rtol=1e-8,
            atol=1e-10
        )
        
        result = simulate_system(model, config)
        
        assert result.success
        
        # Verify steady state is close to analytical prediction
        ss = model.compute_steady_state(V, tau_load)
        omega_final = result.states["angular_speed_rad_s"][-1]
        rel_error = abs(omega_final - ss["angular_speed_rad_s"]) / ss["angular_speed_rad_s"]
        assert rel_error < 0.01
    
    def test_small_load_torque_001_accepted(self):
        """Small load torque (0.001 N·m) should be accepted."""
        R, L = 1.0, 0.5
        J, b = 0.01, 0.1
        Kt, Ke = 0.01, 0.01
        V = 12.0
        tau_load = 0.001
        
        model = DCMotorModel(
            R=R, L=L, J=J, b=b, Kt=Kt, Ke=Ke,
            voltage_fn=lambda t: V,
            load_torque_fn=lambda t: tau_load
        )
        
        config = SimulationConfig(
            duration_s=5.0,
            solver="RK45",
            rtol=1e-8,
            atol=1e-10
        )
        
        result = simulate_system(model, config)
        
        assert result.success
        
        # Verify steady state matches analytical
        ss = model.compute_steady_state(V, tau_load)
        omega_final = result.states["angular_speed_rad_s"][-1]
        rel_error = abs(omega_final - ss["angular_speed_rad_s"]) / ss["angular_speed_rad_s"]
        assert rel_error < 0.01
    
    def test_negative_load_torque_accepted(self):
        """
        Negative load torque (assisting load) should be accepted.
        
        Physical interpretation: External force helping the motor
        (e.g., motor going downhill, or being pushed).
        """
        R, L = 1.0, 0.5
        J, b = 0.01, 0.1
        Kt, Ke = 0.01, 0.01
        V = 12.0
        tau_load = -0.002  # Assisting load
        
        model = DCMotorModel(
            R=R, L=L, J=J, b=b, Kt=Kt, Ke=Ke,
            voltage_fn=lambda t: V,
            load_torque_fn=lambda t: tau_load
        )
        
        config = SimulationConfig(
            duration_s=5.0,
            solver="RK45",
            rtol=1e-8,
            atol=1e-10
        )
        
        result = simulate_system(model, config)
        
        assert result.success
        
        # With assisting load, speed should be higher than zero-load case
        ss_assisted = model.compute_steady_state(V, tau_load)
        ss_no_load = model.compute_steady_state(V, 0.0)
        
        assert ss_assisted["angular_speed_rad_s"] > ss_no_load["angular_speed_rad_s"]
        
        # Verify numerical matches analytical
        omega_final = result.states["angular_speed_rad_s"][-1]
        rel_error = abs(omega_final - ss_assisted["angular_speed_rad_s"]) / ss_assisted["angular_speed_rad_s"]
        assert rel_error < 0.01
