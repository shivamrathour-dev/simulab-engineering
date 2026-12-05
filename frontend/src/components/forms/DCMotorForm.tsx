import { useState } from 'react';
import type { DCMotorParameters, InitialConditions, InputVoltage, LoadTorque, SimulationConfig } from '../../types/simulation';

interface DCMotorFormProps {
  onSubmit: (params: {
    parameters: DCMotorParameters;
    initial_conditions: InitialConditions;
    input_voltage: InputVoltage;
    load_torque: LoadTorque;
    simulation_config: SimulationConfig;
  }) => void;
  isLoading: boolean;
}

export default function DCMotorForm({ onSubmit, isLoading }: DCMotorFormProps) {
  const [parameters, setParameters] = useState<DCMotorParameters>({
    R: 1.0,
    L: 0.5,
    J: 0.01,
    b: 0.1,
    Kt: 0.01,
    Ke: 0.01,
  });

  const [initialConditions, setInitialConditions] = useState<InitialConditions>({
    current_A: 0.0,
    angular_speed_rad_s: 0.0,
  });

  const [voltage, setVoltage] = useState<InputVoltage>({
    type: 'step',
    amplitude: 12.0,
    start_time: 0.0,
  });

  const [loadTorque, setLoadTorque] = useState<LoadTorque>({
    type: 'constant',
    value: 0.0,
  });

  const [simulationConfig, setSimulationConfig] = useState<SimulationConfig>({
    duration_s: 5.0,
    max_samples: 1000,
    solver: 'RK45',
    rtol: 1e-6,
    atol: 1e-9,
  });

  const [showAdvanced, setShowAdvanced] = useState(false);

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    onSubmit({
      parameters,
      initial_conditions: initialConditions,
      input_voltage: voltage,
      load_torque: loadTorque,
      simulation_config: simulationConfig,
    });
  };

  return (
    <form onSubmit={handleSubmit} className="dc-motor-form">
      {/* Motor Parameters */}
      <div className="form-section">
        <h3 className="section-title">Motor Parameters</h3>
        <div className="form-grid">
          <div className="form-group">
            <label>Armature Resistance (Ω)</label>
            <input
              type="number"
              step="any"
              min="0.01"
              max="100"
              value={parameters.R}
              onChange={(e) => setParameters({ ...parameters, R: parseFloat(e.target.value) })}
              required
            />
          </div>

          <div className="form-group">
            <label>Armature Inductance (H)</label>
            <input
              type="number"
              step="any"
              min="0.001"
              max="10"
              value={parameters.L}
              onChange={(e) => setParameters({ ...parameters, L: parseFloat(e.target.value) })}
              required
            />
          </div>

          <div className="form-group">
            <label>Rotor Inertia (kg·m²)</label>
            <input
              type="number"
              step="any"
              min="0.0001"
              max="1"
              value={parameters.J}
              onChange={(e) => setParameters({ ...parameters, J: parseFloat(e.target.value) })}
              required
            />
          </div>

          <div className="form-group">
            <label>Viscous Friction (N·m·s/rad)</label>
            <input
              type="number"
              step="any"
              min="0.001"
              max="10"
              value={parameters.b}
              onChange={(e) => setParameters({ ...parameters, b: parseFloat(e.target.value) })}
              required
            />
          </div>

          <div className="form-group">
            <label>Torque Constant Kt (N·m/A)</label>
            <input
              type="number"
              step="any"
              min="0.001"
              max="1"
              value={parameters.Kt}
              onChange={(e) => setParameters({ ...parameters, Kt: parseFloat(e.target.value) })}
              required
            />
          </div>

          <div className="form-group">
            <label>Back-EMF Constant Ke (V·s/rad)</label>
            <input
              type="number"
              step="any"
              min="0.001"
              max="1"
              value={parameters.Ke}
              onChange={(e) => setParameters({ ...parameters, Ke: parseFloat(e.target.value) })}
              required
            />
          </div>
        </div>
      </div>

      {/* Initial Conditions */}
      <div className="form-section">
        <h3 className="section-title">Initial Conditions</h3>
        <div className="form-grid">
          <div className="form-group">
            <label>Initial Current (A)</label>
            <input
              type="number"
              step="any"
              min="-100"
              max="100"
              value={initialConditions.current_A}
              onChange={(e) => setInitialConditions({ ...initialConditions, current_A: parseFloat(e.target.value) })}
            />
          </div>

          <div className="form-group">
            <label>Initial Angular Speed (rad/s)</label>
            <input
              type="number"
              step="any"
              min="-1000"
              max="1000"
              value={initialConditions.angular_speed_rad_s}
              onChange={(e) => setInitialConditions({ ...initialConditions, angular_speed_rad_s: parseFloat(e.target.value) })}
            />
          </div>
        </div>
      </div>

      {/* Inputs */}
      <div className="form-section">
        <h3 className="section-title">Input Signals</h3>
        <div className="form-grid">
          <div className="form-group">
            <label>Voltage Type</label>
            <select
              value={voltage.type}
              onChange={(e) => setVoltage({ ...voltage, type: e.target.value as 'step' | 'constant' })}
            >
              <option value="step">Step</option>
              <option value="constant">Constant</option>
            </select>
          </div>

          <div className="form-group">
            <label>Voltage Amplitude (V)</label>
            <input
              type="number"
              step="any"
              min="-100"
              max="100"
              value={voltage.amplitude}
              onChange={(e) => setVoltage({ ...voltage, amplitude: parseFloat(e.target.value) })}
              required
            />
          </div>

          {voltage.type === 'step' && (
            <div className="form-group">
              <label>Step Start Time (s)</label>
              <input
                type="number"
                step="any"
                min="0"
                value={voltage.start_time || 0}
                onChange={(e) => setVoltage({ ...voltage, start_time: parseFloat(e.target.value) })}
              />
            </div>
          )}

          <div className="form-group">
            <label>Load Torque (N·m)</label>
            <input
              type="number"
              step="any"
              min="-10"
              max="10"
              value={loadTorque.value}
              onChange={(e) => setLoadTorque({ ...loadTorque, value: parseFloat(e.target.value) })}
            />
          </div>
        </div>
      </div>

      {/* Simulation Configuration */}
      <div className="form-section">
        <h3 className="section-title">Simulation Configuration</h3>
        <div className="form-grid">
          <div className="form-group">
            <label>Duration (s)</label>
            <input
              type="number"
              step="any"
              min="0.001"
              max="60"
              value={simulationConfig.duration_s}
              onChange={(e) => setSimulationConfig({ ...simulationConfig, duration_s: parseFloat(e.target.value) })}
              required
            />
          </div>

          <div className="form-group">
            <label>Solver Method</label>
            <select
              value={simulationConfig.solver}
              onChange={(e) => setSimulationConfig({ ...simulationConfig, solver: e.target.value as any })}
            >
              <option value="RK45">RK45 (Recommended)</option>
              <option value="RK23">RK23</option>
              <option value="DOP853">DOP853</option>
              <option value="BDF">BDF (Stiff)</option>
            </select>
          </div>

          <div className="form-group">
            <label>Max Samples</label>
            <input
              type="number"
              step="1"
              min="100"
              max="100000"
              value={simulationConfig.max_samples}
              onChange={(e) => setSimulationConfig({ ...simulationConfig, max_samples: parseInt(e.target.value) })}
            />
          </div>
        </div>

        {/* Advanced Settings */}
        <button
          type="button"
          className="toggle-advanced"
          onClick={() => setShowAdvanced(!showAdvanced)}
        >
          {showAdvanced ? '▼' : '▶'} Advanced Solver Settings
        </button>

        {showAdvanced && (
          <div className="form-grid advanced-grid">
            <div className="form-group">
              <label>Relative Tolerance (rtol)</label>
              <input
                type="number"
                step="1e-6"
                min="1e-12"
                max="1e-3"
                value={simulationConfig.rtol}
                onChange={(e) => setSimulationConfig({ ...simulationConfig, rtol: parseFloat(e.target.value) })}
              />
            </div>

            <div className="form-group">
              <label>Absolute Tolerance (atol)</label>
              <input
                type="number"
                step="1e-9"
                min="1e-15"
                max="1e-6"
                value={simulationConfig.atol}
                onChange={(e) => setSimulationConfig({ ...simulationConfig, atol: parseFloat(e.target.value) })}
              />
            </div>
          </div>
        )}
      </div>

      {/* Submit Button */}
      <div className="form-actions">
        <button type="submit" className="btn-primary" disabled={isLoading}>
          {isLoading ? 'Running Simulation...' : 'Run Simulation'}
        </button>
      </div>
    </form>
  );
}