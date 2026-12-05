import type { SimulationResponse } from '../../types/simulation';
import { CheckCircle, AlertCircle } from 'lucide-react';

interface ResultsPanelProps {
  result: SimulationResponse | null;
}

export default function ResultsPanel({ result }: ResultsPanelProps) {
  if (!result) {
    return null;
  }

  const { solver_info, metadata, states, outputs } = result;
  
  // Calculate final values
  const finalCurrent = states.current_A[states.current_A.length - 1];
  const finalSpeed = states.angular_speed_rad_s[states.angular_speed_rad_s.length - 1];
  const finalRPM = outputs.angular_speed_rpm[outputs.angular_speed_rpm.length - 1];
  const finalTorque = outputs.electromagnetic_torque_Nm[outputs.electromagnetic_torque_Nm.length - 1];

  return (
    <div className="results-panel">
      {/* Solver Status */}
      <div className="result-section">
        <h3 className="result-section-title">Solver Information</h3>
        <div className="solver-status">
          {solver_info.success ? (
            <div className="status-badge success">
              <CheckCircle size={16} />
              <span>Solver Converged</span>
            </div>
          ) : (
            <div className="status-badge error">
              <AlertCircle size={16} />
              <span>Solver Failed</span>
            </div>
          )}
        </div>
        <div className="info-grid">
          <div className="info-item">
            <span className="info-label">Method:</span>
            <span className="info-value">{solver_info.solver}</span>
          </div>
          <div className="info-item">
            <span className="info-label">Function Evaluations:</span>
            <span className="info-value">{solver_info.nfev}</span>
          </div>
          <div className="info-item">
            <span className="info-label">Status Message:</span>
            <span className="info-value">{solver_info.message}</span>
          </div>
        </div>
      </div>

      {/* Final State Values */}
      <div className="result-section">
        <h3 className="result-section-title">Final State Values</h3>
        <div className="metrics-grid">
          <div className="metric-card">
            <div className="metric-label">Current</div>
            <div className="metric-value">{finalCurrent.toFixed(4)} A</div>
          </div>
          <div className="metric-card">
            <div className="metric-label">Angular Speed</div>
            <div className="metric-value">{finalSpeed.toFixed(4)} rad/s</div>
          </div>
          <div className="metric-card">
            <div className="metric-label">RPM</div>
            <div className="metric-value">{finalRPM.toFixed(2)} RPM</div>
          </div>
          <div className="metric-card">
            <div className="metric-label">Torque</div>
            <div className="metric-value">{finalTorque.toFixed(6)} N·m</div>
          </div>
        </div>
      </div>

      {/* Metadata */}
      <div className="result-section">
        <h3 className="result-section-title">Simulation Metadata</h3>
        <div className="info-grid">
          <div className="info-item">
            <span className="info-label">Model:</span>
            <span className="info-value">{metadata.model_type} v{metadata.model_version}</span>
          </div>
          <div className="info-item">
            <span className="info-label">Timestamp:</span>
            <span className="info-value">{new Date(metadata.timestamp).toLocaleString()}</span>
          </div>
          <div className="info-item">
            <span className="info-label">Duration:</span>
            <span className="info-value">{metadata.simulation_config.duration_s} s</span>
          </div>
          <div className="info-item">
            <span className="info-label">Samples:</span>
            <span className="info-value">{states.current_A.length}</span>
          </div>
        </div>
      </div>
    </div>
  );
}