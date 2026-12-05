"""
Unit tests for DC motor eigenvalue analysis.

Verifies stability and system dynamics through eigenvalue computation.
"""

import pytest
import numpy as np
from simulation_engine.models.dc_motor import DCMotorModel


class TestDCMotorEigenvalues:
    """Test eigenvalue computation and stability analysis."""
    
    def test_eigenvalue_count(self):
        """Should return exactly 2 eigenvalues."""
        model = DCMotorModel(R=1.0, L=0.5, J=0.01, b=0.1, Kt=0.01, Ke=0.01)
        eigenvalues = model.compute_eigenvalues()
        assert len(eigenvalues) == 2
    
    def test_eigenvalues_negative_real_parts(self):
        """
        For positive parameters, eigenvalues should have negative real parts.
        This ensures asymptotic stability.
        """
        model = DCMotorModel(R=1.0, L=0.5, J=0.01, b=0.1, Kt=0.01, Ke=0.01)
        eigenvalues = model.compute_eigenvalues()
        
        for eig in eigenvalues:
            assert eig.real < 0, f"Eigenvalue {eig} has non-negative real part"
    
    def test_eigenvalues_typical_motor(self):
        """
        Test eigenvalues for a typical small DC motor.
        
        Parameters chosen to give well-separated electrical and mechanical dynamics.
        """
        model = DCMotorModel(
            R=1.0,     # 1 Ω
            L=0.5,     # 0.5 H
            J=0.01,    # 0.01 kg·m²
            b=0.1,     # 0.1 N·m·s/rad
            Kt=0.01,   # 0.01 N·m/A
            Ke=0.01    # 0.01 V·s/rad
        )
        eigenvalues = model.compute_eigenvalues()
        
        # Both should be real and negative
        assert np.all(np.isreal(eigenvalues)) or np.all(eigenvalues.imag == 0)
        assert np.all(eigenvalues.real < 0)
    
    def test_eigenvalues_underdamped_case(self):
        """
        Test a parameter set that gives complex eigenvalues (underdamped).
        
        When the discriminant Δ < 0, we get complex conjugate eigenvalues.
        """
        # Choose parameters to create underdamped response
        model = DCMotorModel(
            R=0.5,
            L=0.1,
            J=0.001,
            b=0.01,
            Kt=0.05,
            Ke=0.05
        )
        eigenvalues = model.compute_eigenvalues()
        
        # Should be complex conjugates
        if eigenvalues[0].imag != 0:
            assert abs(eigenvalues[0].real - eigenvalues[1].real) < 1e-10
            assert abs(eigenvalues[0].imag + eigenvalues[1].imag) < 1e-10
        
        # Real parts should still be negative
        assert eigenvalues[0].real < 0
        assert eigenvalues[1].real < 0
    
    def test_eigenvalues_overdamped_case(self):
        """
        Test a parameter set that gives real eigenvalues (overdamped).
        
        Large R and b relative to L and J typically give overdamped response.
        """
        model = DCMotorModel(
            R=10.0,
            L=0.5,
            J=0.1,
            b=1.0,
            Kt=0.01,
            Ke=0.01
        )
        eigenvalues = model.compute_eigenvalues()
        
        # Should be real
        assert abs(eigenvalues[0].imag) < 1e-10
        assert abs(eigenvalues[1].imag) < 1e-10
        
        # Both negative
        assert eigenvalues[0].real < 0
        assert eigenvalues[1].real < 0
    
    def test_eigenvalues_match_manual_calculation(self):
        """
        Verify eigenvalues against manual calculation.
        
        For the state matrix:
        A = [ -R/L    -Ke/L  ]
            [  Kt/J    -b/J  ]
        
        Characteristic equation: λ² + (R/L + b/J)·λ + (R·b + Ke·Kt)/(L·J) = 0
        """
        R, L = 2.0, 1.0
        J, b = 0.02, 0.2
        Kt, Ke = 0.02, 0.02
        
        model = DCMotorModel(R=R, L=L, J=J, b=b, Kt=Kt, Ke=Ke)
        eigenvalues = model.compute_eigenvalues()
        
        # Manual calculation
        a11 = -R / L  # -2.0
        a12 = -Ke / L  # -0.02
        a21 = Kt / J  # 1.0
        a22 = -b / J  # -10.0
        
        # Trace and determinant
        trace = a11 + a22  # -12.0
        det = a11 * a22 - a12 * a21  # 20.0 - (-0.02) = 20.02
        
        # Eigenvalues from characteristic equation: λ = (-b ± √Δ) / 2a
        # For characteristic equation: λ² - trace·λ + det = 0
        discriminant = trace**2 - 4*det
        lambda1 = (trace + np.sqrt(discriminant)) / 2
        lambda2 = (trace - np.sqrt(discriminant)) / 2
        
        # Sort both for comparison
        eig_computed = np.sort_complex(eigenvalues)
        eig_expected = np.sort_complex(np.array([lambda1, lambda2]))
        
        assert np.allclose(eig_computed, eig_expected, atol=1e-10)
    
    def test_eigenvalues_stability_multiple_cases(self):
        """Test that various parameter combinations all give stable eigenvalues."""
        test_cases = [
            # (R, L, J, b, Kt, Ke)
            (1.0, 0.5, 0.01, 0.1, 0.01, 0.01),
            (0.5, 0.2, 0.005, 0.05, 0.015, 0.015),
            (2.0, 1.0, 0.02, 0.2, 0.02, 0.02),
            (5.0, 2.0, 0.05, 0.5, 0.05, 0.05),
            (0.1, 0.05, 0.001, 0.01, 0.005, 0.005),
        ]
        
        for R, L, J, b, Kt, Ke in test_cases:
            model = DCMotorModel(R=R, L=L, J=J, b=b, Kt=Kt, Ke=Ke)
            eigenvalues = model.compute_eigenvalues()
            
            for eig in eigenvalues:
                assert eig.real < 0, (
                    f"Unstable eigenvalue {eig} for parameters "
                    f"R={R}, L={L}, J={J}, b={b}, Kt={Kt}, Ke={Ke}"
                )
