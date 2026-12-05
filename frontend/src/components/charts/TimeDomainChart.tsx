import Plot from 'react-plotly.js';
import type { SimulationResponse } from '../../types/simulation';

interface TimeDomainChartProps {
  result: SimulationResponse | null;
}

export default function TimeDomainChart({ result }: TimeDomainChartProps) {
  if (!result) {
    return (
      <div className="chart-empty-state">
        <p>No simulation results yet. Configure parameters and run simulation.</p>
      </div>
    );
  }

  const { time, states, outputs } = result;

  return (
    <div className="time-domain-charts">
      {/* Current vs Time */}
      <div className="chart-container">
        <Plot
          data={[
            {
              x: time,
              y: states.current_A,
              type: 'scatter',
              mode: 'lines',
              name: 'Current',
              line: { color: '#3b82f6', width: 2 },
            },
          ]}
          layout={{
            title: 'Armature Current vs Time',
            xaxis: { title: 'Time (s)', gridcolor: '#374151' },
            yaxis: { title: 'Current (A)', gridcolor: '#374151' },
            paper_bgcolor: '#1e293b',
            plot_bgcolor: '#0f172a',
            font: { color: '#f1f5f9', size: 12 },
            margin: { l: 60, r: 40, t: 50, b: 50 },
            hovermode: 'closest',
          }}
          config={{
            responsive: true,
            displayModeBar: true,
            displaylogo: false,
          }}
          style={{ width: '100%', height: '350px' }}
        />
      </div>

      {/* Angular Speed vs Time */}
      <div className="chart-container">
        <Plot
          data={[
            {
              x: time,
              y: states.angular_speed_rad_s,
              type: 'scatter',
              mode: 'lines',
              name: 'Angular Speed',
              line: { color: '#10b981', width: 2 },
            },
          ]}
          layout={{
            title: 'Angular Speed vs Time',
            xaxis: { title: 'Time (s)', gridcolor: '#374151' },
            yaxis: { title: 'Angular Speed (rad/s)', gridcolor: '#374151' },
            paper_bgcolor: '#1e293b',
            plot_bgcolor: '#0f172a',
            font: { color: '#f1f5f9', size: 12 },
            margin: { l: 60, r: 40, t: 50, b: 50 },
            hovermode: 'closest',
          }}
          config={{
            responsive: true,
            displayModeBar: true,
            displaylogo: false,
          }}
          style={{ width: '100%', height: '350px' }}
        />
      </div>

      {/* RPM vs Time */}
      <div className="chart-container">
        <Plot
          data={[
            {
              x: time,
              y: outputs.angular_speed_rpm,
              type: 'scatter',
              mode: 'lines',
              name: 'RPM',
              line: { color: '#8b5cf6', width: 2 },
            },
          ]}
          layout={{
            title: 'Motor Speed (RPM) vs Time',
            xaxis: { title: 'Time (s)', gridcolor: '#374151' },
            yaxis: { title: 'Speed (RPM)', gridcolor: '#374151' },
            paper_bgcolor: '#1e293b',
            plot_bgcolor: '#0f172a',
            font: { color: '#f1f5f9', size: 12 },
            margin: { l: 60, r: 40, t: 50, b: 50 },
            hovermode: 'closest',
          }}
          config={{
            responsive: true,
            displayModeBar: true,
            displaylogo: false,
          }}
          style={{ width: '100%', height: '350px' }}
        />
      </div>

      {/* Torque vs Time */}
      <div className="chart-container">
        <Plot
          data={[
            {
              x: time,
              y: outputs.electromagnetic_torque_Nm,
              type: 'scatter',
              mode: 'lines',
              name: 'Torque',
              line: { color: '#f59e0b', width: 2 },
            },
          ]}
          layout={{
            title: 'Electromagnetic Torque vs Time',
            xaxis: { title: 'Time (s)', gridcolor: '#374151' },
            yaxis: { title: 'Torque (N·m)', gridcolor: '#374151' },
            paper_bgcolor: '#1e293b',
            plot_bgcolor: '#0f172a',
            font: { color: '#f1f5f9', size: 12 },
            margin: { l: 60, r: 40, t: 50, b: 50 },
            hovermode: 'closest',
          }}
          config={{
            responsive: true,
            displayModeBar: true,
            displaylogo: false,
          }}
          style={{ width: '100%', height: '350px' }}
        />
      </div>
    </div>
  );
}