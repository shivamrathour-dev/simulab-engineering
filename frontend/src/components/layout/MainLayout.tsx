import { ReactNode, useState, useEffect } from 'react';
import {
  LayoutDashboard,
  Library,
  FlaskConical,
  LineChart,
  FolderOpen,
  Settings,
  Menu,
  X,
  Activity
} from 'lucide-react';
import { checkBackendHealth } from '../../api/simulation';

interface MainLayoutProps {
  children: ReactNode;
}

export default function MainLayout({ children }: MainLayoutProps) {
  const [sidebarOpen, setSidebarOpen] = useState(true);
  const [backendStatus, setBackendStatus] = useState<'connected' | 'disconnected' | 'checking'>('checking');

  useEffect(() => {
    checkHealth();
    const interval = setInterval(checkHealth, 10000); // Check every 10s
    return () => clearInterval(interval);
  }, []);

  const checkHealth = async () => {
    try {
      await checkBackendHealth();
      setBackendStatus('connected');
    } catch {
      setBackendStatus('disconnected');
    }
  };

  const navItems = [
    { icon: LayoutDashboard, label: 'Dashboard', disabled: true },
    { icon: Library, label: 'Model Library', disabled: true },
    { icon: FlaskConical, label: 'Simulation Workspace', disabled: false, active: true },
    { icon: LineChart, label: 'Analysis', disabled: true },
    { icon: FolderOpen, label: 'Projects', disabled: true },
    { icon: Settings, label: 'Settings', disabled: true },
  ];

  return (
    <div className="layout-container">
      {/* Sidebar */}
      <aside className={`sidebar ${sidebarOpen ? 'open' : 'closed'}`}>
        <div className="sidebar-header">
          <div className="logo">
            <FlaskConical className="logo-icon" />
            <span className="logo-text">SimuLab</span>
          </div>
        </div>

        <nav className="sidebar-nav">
          {navItems.map((item, index) => (
            <button
              key={index}
              className={`nav-item ${item.active ? 'active' : ''} ${item.disabled ? 'disabled' : ''}`}
              disabled={item.disabled}
            >
              <item.icon className="nav-icon" />
              <span className="nav-label">{item.label}</span>
              {item.disabled && <span className="coming-soon">Coming Soon</span>}
            </button>
          ))}
        </nav>

        <div className="sidebar-footer">
          <div className="version-info">v0.1.0 • Phase 1</div>
        </div>
      </aside>

      {/* Main Content */}
      <div className="main-content">
        {/* Top Header */}
        <header className="top-header">
          <div className="header-left">
            <button
              className="menu-toggle"
              onClick={() => setSidebarOpen(!sidebarOpen)}
            >
              {sidebarOpen ? <X size={20} /> : <Menu size={20} />}
            </button>
            <div className="breadcrumb">
              <span className="breadcrumb-item">Simulation Workspace</span>
              <span className="breadcrumb-separator">/</span>
              <span className="breadcrumb-item active">DC Motor Open-Loop</span>
            </div>
          </div>

          <div className="header-right">
            <div className={`backend-status ${backendStatus}`}>
              <Activity size={16} />
              <span>
                {backendStatus === 'connected' && 'Backend Connected'}
                {backendStatus === 'disconnected' && 'Backend Disconnected'}
                {backendStatus === 'checking' && 'Checking...'}
              </span>
            </div>
          </div>
        </header>

        {/* Page Content */}
        <main className="page-content">{children}</main>
      </div>
    </div>
  );
}