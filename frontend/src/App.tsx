import { useState } from 'react'
import './App.css'

function App() {
  const [connected, setConnected] = useState<boolean | null>(null)

  const checkBackend = async () => {
    try {
      const response = await fetch('http://127.0.0.1:8000/health')
      const data = await response.json()
      setConnected(data.status === 'healthy')
    } catch (error) {
      setConnected(false)
    }
  }

  return (
    <div className="app">
      <header className="app-header">
        <h1>SimuLab</h1>
        <p>Engineering Simulation & Analysis Studio</p>
      </header>
      
      <main className="app-main">
        <div className="status-card">
          <h2>Phase 0: Foundation</h2>
          <p>Project structure created. Ready for Phase 1 implementation.</p>
          
          <div className="backend-check">
            <button onClick={checkBackend}>Check Backend Connection</button>
            {connected !== null && (
              <p className={connected ? 'status-ok' : 'status-error'}>
                Backend: {connected ? '✓ Connected' : '✗ Not Connected'}
              </p>
            )}
          </div>
        </div>
        
        <div className="features">
          <h3>Planned Features (Phase 1 MVP)</h3>
          <ul>
            <li>DC Motor Open-Loop Simulation</li>
            <li>Interactive Parameter Configuration</li>
            <li>Real-Time Plotly Visualization</li>
            <li>Mathematically Validated Results</li>
          </ul>
        </div>
      </main>
      
      <footer className="app-footer">
        <p>Version 0.1.0 | Phase 0</p>
      </footer>
    </div>
  )
}

export default App
