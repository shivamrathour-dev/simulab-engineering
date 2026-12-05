/**
 * Main simulation page.
 * 
 * Layout: parameter form + results chart.
 */

import { useState } from 'react';
import { AlertCircle } from 'lucide-react';
import DCMotorForm from '../components/forms/DCMotorForm';
import TimeDomainChart from '../components/charts/TimeDomainChart';
import ResultsPanel from '../components/results/ResultsPanel';
import { runDCMotorSimulation } from '../api/simulation';
import type { SimulationRequest, SimulationResponse } from '../types/simulation';

export default function SimulationPage() {
  const [result, setResult] = useState<SimulationResponse | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const handleSimulationSubmit = async (request: SimulationRequest) => {
    setLoading(true);
    setError(null);

    try {
      const response = await runDCMotorSimulation(request);
      setResult(response);
    } catch (err) {
      const errorMessage = err instanceof Error ? err.message : 'Unknown error occurred';
      setError(errorMessage);
      console.error('Simulation error:', err);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="simulation-workspace">
      <div className="workspace-header">
        <h1 className="workspace-title">DC Motor Open-Loop Simulation</h1>
        <p className="workspace-subtitle">
          Configure motor parameters and run a validated numerical simulation
        </p>
      </div>

      <div className="workspace-layout">
        {/* Left Panel: Parameters */}
        <div className="workspace-panel parameters-panel">
          <div className="panel-header">
            <h2 className="panel-title">Parameters</h2>
          </div>
          <div className="panel-content">
            <DCMotorForm onSubmit={handleSimulationSubmit} isLoading={loading} />
          </div>
        </div>

        {/* Right Panel: Results */}
        <div className="workspace-panel results-panel-container">
          <div className="panel-header">
            <h2 className="panel-title">Results</h2>
          </div>
          <div className="panel-content">
            {/* Error Display */}
            {error && (
              <div className="error-banner">
                <AlertCircle size={20} />
                <div>
                  <div className="error-title">Simulation Failed</div>
                  <div className="error-message">{error}</div>
                </div>
              </div>
            )}

            {/* Loading State */}
            {loading && (
              <div className="loading-state">
                <div className="spinner"></div>
                <p>Running simulation...</p>
              </div>
            )}

            {/* Results Display */}
            {!loading && !error && (
              <>
                <TimeDomainChart result={result} />
                <ResultsPanel result={result} />
              </>
            )}
          </div>
        </div>
      </div>
    </div>
  );
}
