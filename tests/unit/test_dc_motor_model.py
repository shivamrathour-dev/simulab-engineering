"""
Unit tests for DC motor model.

Tests parameter validation, state initialization, and basic model structure.
"""

import pytest
import numpy as np
from simulation_engine.models.dc_motor import DCMotorModel


class TestDCMotorModelValidation:
    """Test parameter validation."""
    
    def test_valid_parameters(self):
        """Valid parameters should not raise an error."""
        model = DCMotorModel(
            R=1.0, L=0.5, J=0.01, b=0.1, Kt=0.01, Ke=0.01
        )
        assert model.R == 1.0
        assert model.L == 0.5
    
    def test_negative_resistance_rejected(self):
        """Negative resistance should raise ValueError."""
        with pytest.raises(ValueError, match="Armature resistance R must be positive"):
            DCMotorModel(R=-1.0, L=0.5, J=0.01, b=0.1, Kt=0.01, Ke=0.01)
    
    def test_zero_resistance_rejected(self):
        """Zero resistance should raise ValueError."""
        with pytest.raises(ValueError, match="Armature resistance R must be positive"):
            DCMotorModel(R=0.0, L=0.5, J=0.01, b=0.1, Kt=0.01, Ke=0.01)
    
    def test_negative_inductance_rejected(self):
        """Negative inductance should raise ValueError."""
        with pytest.raises(ValueError, match="Armature inductance L must be positive"):
            DCMotorModel(R=1.0, L=-0.5, J=0.01, b=0.1, Kt=0.01, Ke=0.01)
    
    def test_zero_inductance_rejected(self):
        """Zero inductance should raise ValueError."""
        with pytest.raises(ValueError, match="Armature inductance L must be positive"):
            DCMotorModel(R=1.0, L=0.0, J=0.01, b=0.1, Kt=0.01, Ke=0.01)
    
    def test_negative_inertia_rejected(self):
        """Negative inertia should raise ValueError."""
        with pytest.raises(ValueError, match="Rotor inertia J must be positive"):
            DCMotorModel(R=1.0, L=0.5, J=-0.01, b=0.1, Kt=0.01, Ke=0.01)
    
    def test_zero_inertia_rejected(self):
        """Zero inertia should raise ValueError."""
        with pytest.raises(ValueError, match="Rotor inertia J must be positive"):
            DCMotorModel(R=1.0, L=0.5, J=0.0, b=0.1, Kt=0.01, Ke=0.01)
    
    def test_negative_friction_rejected(self):
        """Negative friction should raise ValueError."""
        with pytest.raises(ValueError, match="Viscous friction b must be positive"):
            DCMotorModel(R=1.0, L=0.5, J=0.01, b=-0.1, Kt=0.01, Ke=0.01)
    
    def test_zero_friction_rejected(self):
        """Zero friction should raise ValueError."""
        with pytest.raises(ValueError, match="Viscous friction b must be positive"):
            DCMotorModel(R=1.0, L=0.5, J=0.01, b=0.0, Kt=0.01, Ke=0.01)
    
    def test_negative_torque_constant_rejected(self):
        """Negative torque constant should raise ValueError."""
        with pytest.raises(ValueError, match="Torque constant Kt must be positive"):
            DCMotorModel(R=1.0, L=0.5, J=0.01, b=0.1, Kt=-0.01, Ke=0.01)
    
    def test_zero_torque_constant_rejected(self):
        """Zero torque constant should raise ValueError."""
        with pytest.raises(ValueError, match="Torque constant Kt must be positive"):
            DCMotorModel(R=1.0, L=0.5, J=0.01, b=0.1, Kt=0.0, Ke=0.01)
    
    def test_negative_back_emf_constant_rejected(self):
        """Negative back-EMF constant should raise ValueError."""
        with pytest.raises(ValueError, match="Back-EMF constant Ke must be positive"):
            DCMotorModel(R=1.0, L=0.5, J=0.01, b=0.1, Kt=0.01, Ke=-0.01)
    
    def test_zero_back_emf_constant_rejected(self):
        """Zero back-EMF constant should raise ValueError."""
        with pytest.raises(ValueError, match="Back-EMF constant Ke must be positive"):
            DCMotorModel(R=1.0, L=0.5, J=0.01, b=0.1, Kt=0.01, Ke=0.0)


class TestDCMotorModelState:
    """Test state vector properties."""
    
    def test_state_dimension(self):
        """State dimension should be 2 (current and angular speed)."""
        model = DCMotorModel(R=1.0, L=0.5, J=0.01, b=0.1, Kt=0.01, Ke=0.01)
        assert model.get_state_dimension() == 2
    
    def test_initial_state_default(self):
        """Default initial state should be zero."""
        model = DCMotorModel(R=1.0, L=0.5, J=0.01, b=0.1, Kt=0.01, Ke=0.01)
        x0 = model.get_initial_state()
        assert len(x0) == 2
        assert x0[0] == 0.0  # current
        assert x0[1] == 0.0  # angular speed
    
    def test_initial_state_custom(self):
        """Custom initial conditions should be preserved."""
        model = DCMotorModel(
            R=1.0, L=0.5, J=0.01, b=0.1, Kt=0.01, Ke=0.01,
            i0=2.5, omega0=10.0
        )
        x0 = model.get_initial_state()
        assert x0[0] == 2.5
        assert x0[1] == 10.0
    
    def test_state_names(self):
        """State names should match expected order."""
        model = DCMotorModel(R=1.0, L=0.5, J=0.01, b=0.1, Kt=0.01, Ke=0.01)
        names = model.get_state_names()
        assert names == ["current_A", "angular_speed_rad_s"]


class TestDCMotorModelOutputs:
    """Test output computation."""
    
    def test_output_keys(self):
        """Output dictionary should have expected keys."""
        model = DCMotorModel(R=1.0, L=0.5, J=0.01, b=0.1, Kt=0.01, Ke=0.01)
        x = np.array([1.0, 10.0])
        outputs = model.compute_outputs(0.0, x)
        
        expected_keys = {
            "current_A",
            "angular_speed_rad_s",
            "angular_speed_rpm",
            "electromagnetic_torque_Nm",
            "back_emf_V",
            "angular_acceleration_rad_s2"
        }
        assert set(outputs.keys()) == expected_keys
    
    def test_output_current(self):
        """Output current should match state."""
        model = DCMotorModel(R=1.0, L=0.5, J=0.01, b=0.1, Kt=0.01, Ke=0.01)
        x = np.array([2.5, 10.0])
        outputs = model.compute_outputs(0.0, x)
        assert outputs["current_A"] == 2.5
    
    def test_output_angular_speed(self):
        """Output angular speed should match state."""
        model = DCMotorModel(R=1.0, L=0.5, J=0.01, b=0.1, Kt=0.01, Ke=0.01)
        x = np.array([1.0, 20.0])
        outputs = model.compute_outputs(0.0, x)
        assert outputs["angular_speed_rad_s"] == 20.0
    
    def test_output_rpm_conversion(self):
        """RPM should be correctly converted from rad/s."""
        model = DCMotorModel(R=1.0, L=0.5, J=0.01, b=0.1, Kt=0.01, Ke=0.01)
        omega_rad_s = 2.0 * np.pi  # 1 revolution per second
        x = np.array([1.0, omega_rad_s])
        outputs = model.compute_outputs(0.0, x)
        assert abs(outputs["angular_speed_rpm"] - 60.0) < 1e-10
    
    def test_electromagnetic_torque(self):
        """Electromagnetic torque should equal Kt * i."""
        model = DCMotorModel(R=1.0, L=0.5, J=0.01, b=0.1, Kt=0.015, Ke=0.015)
        i = 3.0
        x = np.array([i, 10.0])
        outputs = model.compute_outputs(0.0, x)
        expected_torque = 0.015 * 3.0
        assert abs(outputs["electromagnetic_torque_Nm"] - expected_torque) < 1e-10
    
    def test_back_emf(self):
        """Back-EMF should equal Ke * omega."""
        model = DCMotorModel(R=1.0, L=0.5, J=0.01, b=0.1, Kt=0.015, Ke=0.015)
        omega = 50.0
        x = np.array([1.0, omega])
        outputs = model.compute_outputs(0.0, x)
        expected_back_emf = 0.015 * 50.0
        assert abs(outputs["back_emf_V"] - expected_back_emf) < 1e-10


class TestDCMotorModelMetadata:
    """Test metadata generation."""
    
    def test_metadata_structure(self):
        """Metadata should contain expected keys."""
        model = DCMotorModel(R=1.0, L=0.5, J=0.01, b=0.1, Kt=0.01, Ke=0.01)
        metadata = model.get_metadata()
        assert "model_type" in metadata
        assert "model_version" in metadata
        assert "parameters" in metadata
        assert "initial_conditions" in metadata
    
    def test_metadata_model_type(self):
        """Model type should be 'dc_motor'."""
        model = DCMotorModel(R=1.0, L=0.5, J=0.01, b=0.1, Kt=0.01, Ke=0.01)
        metadata = model.get_metadata()
        assert metadata["model_type"] == "dc_motor"
    
    def test_metadata_parameters(self):
        """Metadata should include all parameters."""
        model = DCMotorModel(R=1.5, L=0.3, J=0.02, b=0.15, Kt=0.012, Ke=0.012)
        metadata = model.get_metadata()
        params = metadata["parameters"]
        assert params["R_ohm"] == 1.5
        assert params["L_henry"] == 0.3
        assert params["J_kg_m2"] == 0.02
        assert params["b_Nm_s_per_rad"] == 0.15
        assert params["Kt_Nm_per_A"] == 0.012
        assert params["Ke_V_s_per_rad"] == 0.012
