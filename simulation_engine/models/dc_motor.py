"""
DC Motor Mathematical Model

Armature-controlled permanent-magnet DC motor with coupled electrical 
and mechanical dynamics.

Governing Equations:
-------------------
Electrical: V(t) = L·di/dt + R·i(t) + Ke·ω(t)
Mechanical: J·dω/dt + b·ω(t) = Kt·i(t) - τ_load(t)

State-Space Form:
----------------
State vector: x = [i, ω]ᵀ
where:
  i  = armature current (A)
  ω  = angular speed (rad/s)

State equations:
  di/dt = (V - R·i - Ke·ω) / L
  dω/dt = (Kt·i - b·ω - τ_load) / J

Sign Conventions:
----------------
- Positive voltage V: drives current into motor
- Positive current i: produces positive torque
- Positive angular speed ω: counterclockwise rotation (right-hand rule)
- Positive load torque τ_load: opposes motor torque (resistive load)
- Back-EMF Ke·ω: opposes applied voltage (Lenz's law)

SI Unit Convention:
------------------
When using consistent SI units (V, A, rad/s, N·m), the torque constant Kt 
and back-EMF constant Ke are numerically equal: Kt = Ke

This implementation assumes SI units and Kt = Ke.
"""

from typing import Dict, Any, Callable
import numpy as np
from numpy.typing import NDArray

from simulation_engine.models.base import DynamicSystemModel


class DCMotorModel(DynamicSystemModel):
    """
    Armature-controlled DC motor model.
    
    Parameters (all must be positive):
        R: Armature resistance (Ω)
        L: Armature inductance (H)
        J: Rotor inertia (kg·m²)
        b: Viscous friction coefficient (N·m·s/rad)
        Kt: Torque constant (N·m/A)
        Ke: Back-EMF constant (V·s/rad)
        
    Initial conditions:
        i0: Initial armature current (A)
        omega0: Initial angular speed (rad/s)
        
    Inputs:
        voltage_fn: Function V(t) returning voltage (V)
        load_torque_fn: Function τ_load(t) returning load torque (N·m)
    """
    
    def __init__(
        self,
        R: float,
        L: float,
        J: float,
        b: float,
        Kt: float,
        Ke: float,
        i0: float = 0.0,
        omega0: float = 0.0,
        voltage_fn: Callable[[float], float] = lambda t: 0.0,
        load_torque_fn: Callable[[float], float] = lambda t: 0.0
    ):
        """
        Initialize DC motor model.
        
        Args:
            R: Armature resistance (Ω)
            L: Armature inductance (H)
            J: Rotor inertia (kg·m²)
            b: Viscous friction coefficient (N·m·s/rad)
            Kt: Torque constant (N·m/A)
            Ke: Back-EMF constant (V·s/rad)
            i0: Initial current (A)
            omega0: Initial angular speed (rad/s)
            voltage_fn: Input voltage function V(t)
            load_torque_fn: Load torque function τ_load(t)
        """
        self.R = float(R)
        self.L = float(L)
        self.J = float(J)
        self.b = float(b)
        self.Kt = float(Kt)
        self.Ke = float(Ke)
        self.i0 = float(i0)
        self.omega0 = float(omega0)
        self.voltage_fn = voltage_fn
        self.load_torque_fn = load_torque_fn
        
        # Validate parameters on construction
        self.validate_parameters()
    
    def get_state_dimension(self) -> int:
        """Return the number of state variables (2: current and angular speed)."""
        return 2
    
    def get_initial_state(self) -> NDArray[np.float64]:
        """Return the initial state vector [i0, omega0]."""
        return np.array([self.i0, self.omega0], dtype=np.float64)
    
    def state_derivative(
        self, 
        t: float, 
        x: NDArray[np.float64]
    ) -> NDArray[np.float64]:
        """
        Compute state derivatives dx/dt = [di/dt, dω/dt].
        
        Args:
            t: Current time (s)
            x: State vector [i, ω]
            
        Returns:
            State derivative vector [di/dt, dω/dt]
        """
        i = x[0]      # Current (A)
        omega = x[1]  # Angular speed (rad/s)
        
        # Get inputs at current time
        V = self.voltage_fn(t)
        tau_load = self.load_torque_fn(t)
        
        # Electrical subsystem: di/dt = (V - R*i - Ke*omega) / L
        di_dt = (V - self.R * i - self.Ke * omega) / self.L
        
        # Mechanical subsystem: dω/dt = (Kt*i - b*omega - tau_load) / J
        domega_dt = (self.Kt * i - self.b * omega - tau_load) / self.J
        
        return np.array([di_dt, domega_dt], dtype=np.float64)
    
    def compute_outputs(
        self, 
        t: float, 
        x: NDArray[np.float64]
    ) -> Dict[str, float]:
        """
        Compute output variables.
        
        Args:
            t: Current time (s)
            x: State vector [i, ω]
            
        Returns:
            Dictionary with outputs:
                - current_A: Armature current (A)
                - angular_speed_rad_s: Angular speed (rad/s)
                - angular_speed_rpm: Angular speed (RPM)
                - electromagnetic_torque_Nm: Motor torque (N·m)
                - back_emf_V: Back-EMF voltage (V)
                - angular_acceleration_rad_s2: Angular acceleration (rad/s²)
        """
        i = x[0]
        omega = x[1]
        
        # Compute derivative to get angular acceleration
        x_dot = self.state_derivative(t, x)
        angular_acceleration = x_dot[1]
        
        # Electromagnetic torque: τ_em = Kt * i
        torque = self.Kt * i
        
        # Back-EMF: e = Ke * ω
        back_emf = self.Ke * omega
        
        # Convert angular speed to RPM
        rpm = omega * 60.0 / (2.0 * np.pi)
        
        return {
            "current_A": float(i),
            "angular_speed_rad_s": float(omega),
            "angular_speed_rpm": float(rpm),
            "electromagnetic_torque_Nm": float(torque),
            "back_emf_V": float(back_emf),
            "angular_acceleration_rad_s2": float(angular_acceleration)
        }
    
    def get_state_names(self) -> list[str]:
        """Return list of state variable names."""
        return ["current_A", "angular_speed_rad_s"]
    
    def validate_parameters(self) -> None:
        """
        Validate model parameters.
        
        Raises:
            ValueError: If parameters are invalid
        """
        if self.R <= 0:
            raise ValueError(f"Armature resistance R must be positive, got {self.R}")
        if self.L <= 0:
            raise ValueError(f"Armature inductance L must be positive, got {self.L}")
        if self.J <= 0:
            raise ValueError(f"Rotor inertia J must be positive, got {self.J}")
        if self.b <= 0:
            raise ValueError(f"Viscous friction b must be positive, got {self.b}")
        if self.Kt <= 0:
            raise ValueError(f"Torque constant Kt must be positive, got {self.Kt}")
        if self.Ke <= 0:
            raise ValueError(f"Back-EMF constant Ke must be positive, got {self.Ke}")
    
    def get_metadata(self) -> Dict[str, Any]:
        """
        Return model metadata.
        
        Returns:
            Dictionary with model type, version, and parameters
        """
        return {
            "model_type": "dc_motor",
            "model_version": "1.0.0",
            "parameters": {
                "R_ohm": self.R,
                "L_henry": self.L,
                "J_kg_m2": self.J,
                "b_Nm_s_per_rad": self.b,
                "Kt_Nm_per_A": self.Kt,
                "Ke_V_s_per_rad": self.Ke
            },
            "initial_conditions": {
                "current_A": self.i0,
                "angular_speed_rad_s": self.omega0
            }
        }
    
    def compute_eigenvalues(self) -> NDArray[np.complex128]:
        """
        Compute eigenvalues of the state matrix A.
        
        The state matrix for the linearized system is:
        A = [ -R/L    -Ke/L  ]
            [  Kt/J    -b/J  ]
        
        Returns:
            Array of two eigenvalues (complex or real)
        """
        # State matrix elements
        a11 = -self.R / self.L
        a12 = -self.Ke / self.L
        a21 = self.Kt / self.J
        a22 = -self.b / self.J
        
        A = np.array([
            [a11, a12],
            [a21, a22]
        ])
        
        eigenvalues = np.linalg.eigvals(A)
        return eigenvalues
    
    def compute_steady_state(
        self, 
        V_steady: float, 
        tau_load_steady: float
    ) -> Dict[str, float]:
        """
        Compute steady-state values for constant inputs.
        
        At steady state (di/dt = 0, dω/dt = 0):
            ω_ss = (Kt·V - R·τ_load) / (Kt·Ke + R·b)
            i_ss = (b·V + Ke·τ_load) / (Kt·Ke + R·b)
        
        Args:
            V_steady: Constant voltage (V)
            tau_load_steady: Constant load torque (N·m)
            
        Returns:
            Dictionary with steady-state current and angular speed
        """
        denominator = self.Kt * self.Ke + self.R * self.b
        
        omega_ss = (self.Kt * V_steady - self.R * tau_load_steady) / denominator
        i_ss = (self.b * V_steady + self.Ke * tau_load_steady) / denominator
        
        return {
            "current_A": i_ss,
            "angular_speed_rad_s": omega_ss,
            "angular_speed_rpm": omega_ss * 60.0 / (2.0 * np.pi)
        }
