"""
Numerical validation: Solver convergence test.

Verify that tightening solver tolerances produces converged results.
"""

import pytest
import numpy as np
from simulation_engine.models.dc_motor import DCMotorModel
from simulation_engine.solvers.ode_solver import simulate_system
from simulation_engine.types import SimulationConfig


class TestSolverConvergence:
    """Test that solutions converge with tightening tolerances."""
    
    def test_convergence_with_tightening_tolerances(self):
        """
        Run the same simulation with progressively tighter tolerances
        and verify that the solutions converge.
        """
        # Fixed problem setup
        R, L = 1.0, 0.5
        J, b = 0.01, 0.1
        Kt, Ke = 0.01, 0.01
        V = 12.0
        tau_load = 0.005
        
        # Three tolerance levels
        tolerances = [
            (1e-6, 1e-9),   # rtol, atol
            (1e-8, 1e-10),
            (1e-10, 1e-12)
        ]
        
        results = []
        
        for rtol, atol in tolerances:
            model = DCMotorModel(
                R=R, L=L, J=J, b=b, Kt=Kt, Ke=Ke,
                i0=0.0, omega0=0.0,
                voltage_fn=lambda t: V,
                load_torque_fn=lambda t: tau_load
            )
            
            config = SimulationConfig(
                duration_s=5.0,
                solver="RK45",
                rtol=rtol,
                atol=atol
            )
            
            result = simulate_system(model, config)
            assert result.success, f"Simulation failed with rtol={rtol}, atol={atol}"
            
            results.append(result)
        
        # Compare final values between successive tolerance levels
        for i in range(len(results) - 1):
            omega_coarse = results[i].states["angular_speed_rad_s"][-1]
            omega_fine = results[i + 1].states["angular_speed_rad_s"][-1]
            
            i_coarse = results[i].states["current_A"][-1]
            i_fine = results[i + 1].states["current_A"][-1]
            
            # Relative difference should be small (< 0.1%)
            rel_diff_omega = abs(omega_fine - omega_coarse) / omega_fine
            rel_diff_i = abs(i_fine - i_coarse) / i_fine
            
            assert rel_diff_omega < 1e-3, (
                f"Angular speed not converged: "
                f"rtol={tolerances[i][0]} -> {omega_coarse:.8f}, "
                f"rtol={tolerances[i+1][0]} -> {omega_fine:.8f}, "
                f"rel_diff={rel_diff_omega:.4e}"
            )
            assert rel_diff_i < 1e-3, (
                f"Current not converged: "
                f"rtol={tolerances[i][0]} -> {i_coarse:.8f}, "
                f"rtol={tolerances[i+1][0]} -> {i_fine:.8f}, "
                f"rel_diff={rel_diff_i:.4e}"
            )
    
    def test_different_solvers_agree(self):
        """
        Verify that different solver methods produce consistent results.
        """
        R, L = 1.0, 0.5
        J, b = 0.01, 0.1
        Kt, Ke = 0.01, 0.01
        V = 12.0
        
        solvers = ["RK45", "RK23", "DOP853"]
        results = []
        
        for solver in solvers:
            model = DCMotorModel(
                R=R, L=L, J=J, b=b, Kt=Kt, Ke=Ke,
                voltage_fn=lambda t: V,
                load_torque_fn=lambda t: 0.0
            )
            
            config = SimulationConfig(
                duration_s=5.0,
                solver=solver,
                rtol=1e-8,
                atol=1e-10
            )
            
            result = simulate_system(model, config)
            assert result.success, f"Simulation failed with solver {solver}"
            results.append(result)
        
        # Compare all solvers to RK45 (reference)
        omega_ref = results[0].states["angular_speed_rad_s"][-1]
        i_ref = results[0].states["current_A"][-1]
        
        for i, solver in enumerate(solvers[1:], start=1):
            omega = results[i].states["angular_speed_rad_s"][-1]
            i_curr = results[i].states["current_A"][-1]
            
            rel_diff_omega = abs(omega - omega_ref) / omega_ref
            rel_diff_i = abs(i_curr - i_ref) / i_ref
            
            # Different solvers should agree to ~0.1%
            assert rel_diff_omega < 1e-3, (
                f"Solver {solver} disagrees with RK45 on angular speed: "
                f"{rel_diff_omega:.4e}"
            )
            assert rel_diff_i < 1e-3, (
                f"Solver {solver} disagrees with RK45 on current: "
                f"{rel_diff_i:.4e}"
            )
    
    def test_bdf_solver_for_stiff_problem(self):
        """
        Test BDF solver on a relatively stiff problem.
        
        Stiffness arises when electrical time constant << mechanical time constant.
        """
        # Create stiff problem: fast electrical, slow mechanical
        R, L = 10.0, 0.01  # Fast electrical: τ_e = L/R = 0.001 s
        J, b = 0.1, 0.1    # Slow mechanical: τ_m = J/b = 1.0 s
        Kt, Ke = 0.01, 0.01
        V = 12.0
        
        model = DCMotorModel(
            R=R, L=L, J=J, b=b, Kt=Kt, Ke=Ke,
            voltage_fn=lambda t: V,
            load_torque_fn=lambda t: 0.0
        )
        
        # BDF is designed for stiff problems
        config = SimulationConfig(
            duration_s=5.0,
            solver="BDF",
            rtol=1e-6,
            atol=1e-9
        )
        
        result = simulate_system(model, config)
        assert result.success, "BDF solver failed on stiff problem"
        
        # Verify that solution is reasonable (finite and reaches steady state)
        omega_final = result.states["angular_speed_rad_s"][-1]
        i_final = result.states["current_A"][-1]
        
        assert np.isfinite(omega_final)
        assert np.isfinite(i_final)
        
        # Compare to analytical steady state
        ss = model.compute_steady_state(V, 0.0)
        rel_error_omega = abs(omega_final - ss["angular_speed_rad_s"]) / ss["angular_speed_rad_s"]
        
        assert rel_error_omega < 0.01, (
            f"BDF solver did not reach correct steady state: error={rel_error_omega*100:.2f}%"
        )
