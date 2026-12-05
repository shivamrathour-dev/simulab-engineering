"""
Integration tests for simulation API endpoints.

Tests the complete request/response cycle through FastAPI.
"""

import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


class TestDCMotorSimulationAPI:
    """Test DC motor simulation endpoint."""
    
    def test_valid_simulation_returns_200(self):
        """Valid simulation request should return 200 with results."""
        request = {
            "parameters": {
                "R": 1.0,
                "L": 0.5,
                "J": 0.01,
                "b": 0.1,
                "Kt": 0.01,
                "Ke": 0.01
            },
            "initial_conditions": {
                "current_A": 0.0,
                "angular_speed_rad_s": 0.0
            },
            "input_voltage": {
                "type": "step",
                "amplitude": 12.0,
                "start_time": 0.0
            },
            "load_torque": {
                "type": "constant",
                "value": 0.0
            },
            "simulation_config": {
                "duration_s": 1.0,
                "max_samples": 1000,
                "solver": "RK45",
                "rtol": 1e-6,
                "atol": 1e-9
            }
        }
        
        response = client.post("/api/v1/simulation/dc-motor/open-loop", json=request)
        
        assert response.status_code == 200
        data = response.json()
        
        assert data["success"] is True
        assert "time" in data
        assert "states" in data
        assert "outputs" in data
        assert "solver_info" in data
        assert "metadata" in data
    
    def test_response_contains_required_states(self):
        """Response should contain current and angular speed."""
        request = {
            "parameters": {
                "R": 1.0,
                "L": 0.5,
                "J": 0.01,
                "b": 0.1,
                "Kt": 0.01,
                "Ke": 0.01
            },
            "input_voltage": {
                "type": "constant",
                "amplitude": 12.0
            },
            "simulation_config": {
                "duration_s": 0.5,
                "solver": "RK45"
            }
        }
        
        response = client.post("/api/v1/simulation/dc-motor/open-loop", json=request)
        data = response.json()
        
        assert "current_A" in data["states"]
        assert "angular_speed_rad_s" in data["states"]
    
    def test_response_contains_required_outputs(self):
        """Response should contain computed outputs."""
        request = {
            "parameters": {
                "R": 1.0,
                "L": 0.5,
                "J": 0.01,
                "b": 0.1,
                "Kt": 0.01,
                "Ke": 0.01
            },
            "input_voltage": {
                "type": "constant",
                "amplitude": 12.0
            },
            "simulation_config": {
                "duration_s": 0.5,
                "solver": "RK45"
            }
        }
        
        response = client.post("/api/v1/simulation/dc-motor/open-loop", json=request)
        data = response.json()
        
        outputs = data["outputs"]
        assert "electromagnetic_torque_Nm" in outputs
        assert "back_emf_V" in outputs
        assert "angular_speed_rpm" in outputs
        assert "angular_acceleration_rad_s2" in outputs
    
    def test_time_and_state_arrays_same_length(self):
        """Time array and state arrays should have matching lengths."""
        request = {
            "parameters": {
                "R": 1.0,
                "L": 0.5,
                "J": 0.01,
                "b": 0.1,
                "Kt": 0.01,
                "Ke": 0.01
            },
            "input_voltage": {
                "type": "constant",
                "amplitude": 12.0
            },
            "simulation_config": {
                "duration_s": 1.0,
                "max_samples": 500,
                "solver": "RK45"
            }
        }
        
        response = client.post("/api/v1/simulation/dc-motor/open-loop", json=request)
        data = response.json()
        
        time_len = len(data["time"])
        current_len = len(data["states"]["current_A"])
        omega_len = len(data["states"]["angular_speed_rad_s"])
        
        assert time_len == current_len
        assert time_len == omega_len
    
    def test_negative_resistance_rejected(self):
        """Negative resistance should return 422 validation error."""
        request = {
            "parameters": {
                "R": -1.0,  # Invalid
                "L": 0.5,
                "J": 0.01,
                "b": 0.1,
                "Kt": 0.01,
                "Ke": 0.01
            },
            "input_voltage": {
                "type": "constant",
                "amplitude": 12.0
            },
            "simulation_config": {
                "duration_s": 1.0,
                "solver": "RK45"
            }
        }
        
        response = client.post("/api/v1/simulation/dc-motor/open-loop", json=request)
        
        assert response.status_code == 422
    
    def test_excessive_duration_rejected(self):
        """Duration exceeding max should return 422."""
        request = {
            "parameters": {
                "R": 1.0,
                "L": 0.5,
                "J": 0.01,
                "b": 0.1,
                "Kt": 0.01,
                "Ke": 0.01
            },
            "input_voltage": {
                "type": "constant",
                "amplitude": 12.0
            },
            "simulation_config": {
                "duration_s": 100.0,  # Exceeds 60s limit
                "solver": "RK45"
            }
        }
        
        response = client.post("/api/v1/simulation/dc-motor/open-loop", json=request)
        
        assert response.status_code == 422
    
    def test_excessive_max_samples_rejected(self):
        """Max samples exceeding limit should return 422."""
        request = {
            "parameters": {
                "R": 1.0,
                "L": 0.5,
                "J": 0.01,
                "b": 0.1,
                "Kt": 0.01,
                "Ke": 0.01
            },
            "input_voltage": {
                "type": "constant",
                "amplitude": 12.0
            },
            "simulation_config": {
                "duration_s": 1.0,
                "max_samples": 200000,  # Exceeds 100000 limit
                "solver": "RK45"
            }
        }
        
        response = client.post("/api/v1/simulation/dc-motor/open-loop", json=request)
        
        assert response.status_code == 422
    
    def test_invalid_solver_name_rejected(self):
        """Invalid solver name should return 422."""
        request = {
            "parameters": {
                "R": 1.0,
                "L": 0.5,
                "J": 0.01,
                "b": 0.1,
                "Kt": 0.01,
                "Ke": 0.01
            },
            "input_voltage": {
                "type": "constant",
                "amplitude": 12.0
            },
            "simulation_config": {
                "duration_s": 1.0,
                "solver": "INVALID_SOLVER"
            }
        }
        
        response = client.post("/api/v1/simulation/dc-motor/open-loop", json=request)
        
        assert response.status_code == 422
    
    def test_solver_info_included(self):
        """Response should include solver diagnostics."""
        request = {
            "parameters": {
                "R": 1.0,
                "L": 0.5,
                "J": 0.01,
                "b": 0.1,
                "Kt": 0.01,
                "Ke": 0.01
            },
            "input_voltage": {
                "type": "constant",
                "amplitude": 12.0
            },
            "simulation_config": {
                "duration_s": 1.0,
                "solver": "RK45"
            }
        }
        
        response = client.post("/api/v1/simulation/dc-motor/open-loop", json=request)
        data = response.json()
        
        solver_info = data["solver_info"]
        assert "solver" in solver_info
        assert "success" in solver_info
        assert "nfev" in solver_info
        assert solver_info["solver"] == "RK45"
        assert solver_info["success"] is True
    
    def test_metadata_includes_parameters(self):
        """Metadata should echo input parameters."""
        request = {
            "parameters": {
                "R": 1.5,
                "L": 0.3,
                "J": 0.015,
                "b": 0.12,
                "Kt": 0.012,
                "Ke": 0.012
            },
            "input_voltage": {
                "type": "constant",
                "amplitude": 12.0
            },
            "simulation_config": {
                "duration_s": 1.0,
                "solver": "RK45"
            }
        }
        
        response = client.post("/api/v1/simulation/dc-motor/open-loop", json=request)
        data = response.json()
        
        metadata = data["metadata"]
        params = metadata["parameters"]
        
        assert params["R_ohm"] == 1.5
        assert params["L_henry"] == 0.3
        assert params["J_kg_m2"] == 0.015
    
    def test_different_solvers_work(self):
        """Test that different solver methods all work."""
        solvers = ["RK45", "RK23", "DOP853", "BDF"]
        
        for solver in solvers:
            request = {
                "parameters": {
                    "R": 1.0,
                    "L": 0.5,
                    "J": 0.01,
                    "b": 0.1,
                    "Kt": 0.01,
                    "Ke": 0.01
                },
                "input_voltage": {
                    "type": "constant",
                    "amplitude": 12.0
                },
                "simulation_config": {
                    "duration_s": 0.5,
                    "solver": solver
                }
            }
            
            response = client.post("/api/v1/simulation/dc-motor/open-loop", json=request)
            
            assert response.status_code == 200, f"Solver {solver} failed"
            data = response.json()
            assert data["success"] is True, f"Solver {solver} returned success=False"


class TestLoadTorqueAPIValidation:
    """Test API accepts zero and small load torque values."""
    
    def test_zero_load_torque_accepted(self):
        """API should accept zero load torque."""
        request = {
            "parameters": {
                "R": 1.0,
                "L": 0.5,
                "J": 0.01,
                "b": 0.1,
                "Kt": 0.01,
                "Ke": 0.01
            },
            "input_voltage": {
                "type": "constant",
                "amplitude": 12.0
            },
            "load_torque": {
                "type": "constant",
                "value": 0.0
            },
            "simulation_config": {
                "duration_s": 1.0,
                "solver": "RK45"
            }
        }
        
        response = client.post("/api/v1/simulation/dc-motor/open-loop", json=request)
        
        assert response.status_code == 200
        data = response.json()
        assert data["success"] is True
    
    def test_very_small_load_torque_0003_accepted(self):
        """API should accept very small load torque (0.0003 N·m)."""
        request = {
            "parameters": {
                "R": 1.0,
                "L": 0.5,
                "J": 0.01,
                "b": 0.1,
                "Kt": 0.01,
                "Ke": 0.01
            },
            "input_voltage": {
                "type": "constant",
                "amplitude": 12.0
            },
            "load_torque": {
                "type": "constant",
                "value": 0.0003
            },
            "simulation_config": {
                "duration_s": 1.0,
                "solver": "RK45"
            }
        }
        
        response = client.post("/api/v1/simulation/dc-motor/open-loop", json=request)
        
        assert response.status_code == 200
        data = response.json()
        assert data["success"] is True
    
    def test_small_load_torque_001_accepted(self):
        """API should accept small load torque (0.001 N·m)."""
        request = {
            "parameters": {
                "R": 1.0,
                "L": 0.5,
                "J": 0.01,
                "b": 0.1,
                "Kt": 0.01,
                "Ke": 0.01
            },
            "input_voltage": {
                "type": "constant",
                "amplitude": 12.0
            },
            "load_torque": {
                "type": "constant",
                "value": 0.001
            },
            "simulation_config": {
                "duration_s": 1.0,
                "solver": "RK45"
            }
        }
        
        response = client.post("/api/v1/simulation/dc-motor/open-loop", json=request)
        
        assert response.status_code == 200
        data = response.json()
        assert data["success"] is True
    
    def test_negative_load_torque_accepted(self):
        """API should accept negative load torque (assisting load)."""
        request = {
            "parameters": {
                "R": 1.0,
                "L": 0.5,
                "J": 0.01,
                "b": 0.1,
                "Kt": 0.01,
                "Ke": 0.01
            },
            "input_voltage": {
                "type": "constant",
                "amplitude": 12.0
            },
            "load_torque": {
                "type": "constant",
                "value": -0.002
            },
            "simulation_config": {
                "duration_s": 1.0,
                "solver": "RK45"
            }
        }
        
        response = client.post("/api/v1/simulation/dc-motor/open-loop", json=request)
        
        assert response.status_code == 200
        data = response.json()
        assert data["success"] is True
    
    def test_load_torque_within_range(self):
        """Test various load torque values within valid range."""
        test_values = [0.0, 0.0003, 0.001, 0.005, 0.01, -0.001, -0.005]
        
        for load_value in test_values:
            request = {
                "parameters": {
                    "R": 1.0,
                    "L": 0.5,
                    "J": 0.01,
                    "b": 0.1,
                    "Kt": 0.01,
                    "Ke": 0.01
                },
                "input_voltage": {
                    "type": "constant",
                    "amplitude": 12.0
                },
                "load_torque": {
                    "type": "constant",
                    "value": load_value
                },
                "simulation_config": {
                    "duration_s": 0.5,
                    "solver": "RK45"
                }
            }
            
            response = client.post("/api/v1/simulation/dc-motor/open-loop", json=request)
            
            assert response.status_code == 200, f"Failed for load={load_value}"
            data = response.json()
            assert data["success"] is True, f"Simulation failed for load={load_value}"
