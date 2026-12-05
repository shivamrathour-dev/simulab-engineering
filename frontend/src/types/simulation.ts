/**
 * TypeScript interfaces for simulation API.
 * 
 * These types match the backend Pydantic schemas.
 */

// =======================
// Request Types
// =======================

export interface DCMotorParameters {
  R: number;        // Armature resistance (Ω)
  L: number;        // Armature inductance (H)
  J: number;        // Rotor inertia (kg·m²)
  b: number;        // Viscous friction coefficient (N·m·s/rad)
  Kt: number;       // Torque constant (N·m/A)
  Ke: number;       // Back-EMF constant (V·s/rad)
}

export interface InitialConditions {
  current_A: number;
  angular_speed_rad_s: number;
}

export interface InputVoltage {
  type: 'step' | 'constant';
  amplitude: number;
  start_time?: number;
}

export interface LoadTorque {
  type: 'constant';
  value: number;
}

export interface SimulationConfig {
  duration_s: number;
  max_samples?: number;
  solver?: 'RK45' | 'RK23' | 'DOP853' | 'BDF';
  rtol?: number;
  atol?: number;
  max_step?: number | null;
}

export interface SimulationRequest {
  parameters: DCMotorParameters;
  initial_conditions?: InitialConditions;
  input_voltage: InputVoltage;
  load_torque?: LoadTorque;
  simulation_config: SimulationConfig;
}

// =======================
// Response Types
// =======================

export interface SolverInfo {
  solver: string;
  success: boolean;
  status: number;
  message: string;
  nfev: number;
  njev: number;
  nlu: number;
}

export interface SimulationMetadata {
  model_type: string;
  model_version: string;
  parameters: Record<string, number>;
  initial_conditions: Record<string, number>;
  simulation_config: Record<string, any>;
  timestamp: string;
}

export interface SimulationResponse {
  success: boolean;
  time: number[];
  states: {
    current_A: number[];
    angular_speed_rad_s: number[];
  };
  outputs: {
    electromagnetic_torque_Nm: number[];
    back_emf_V: number[];
    angular_speed_rpm: number[];
    angular_acceleration_rad_s2: number[];
  };
  solver_info: SolverInfo;
  metadata: SimulationMetadata;
}

export interface ErrorDetail {
  type: 'INVALID_PARAMETERS' | 'SOLVER_FAILURE' | 'NON_FINITE_VALUES' | 'COMPUTATION_LIMIT_EXCEEDED';
  message: string;
  details?: Record<string, any>;
}

export interface ErrorResponse {
  success: boolean;
  error: ErrorDetail;
}
