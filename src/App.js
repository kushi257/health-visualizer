import React from 'react';
import { BrowserRouter as Router, Routes, Route, Link } from 'react-router-dom';
import Dashboard from './components/Dashboard';
import InsightsPanel from './components/InsightsPanel';
import AlertsPanel from './components/AlertsPanel';
import './App.css';

function App() {
  return (
    <Router>
      <div className="app">
        <nav className="navbar">
          <div className="nav-brand">
            <span className="brand-icon">💓</span>
            <span className="brand-name">HealthViz AI</span>
          </div>
          <div className="nav-links">
            <Link to="/">Dashboard</Link>
            <Link to="/insights">Insights</Link>
            <Link to="/alerts">Alerts</Link>
          </div>
        </nav>
        <div className="main-content">
          <Routes>
            <Route path="/" element={<Dashboard />} />
            <Route path="/insights" element={<InsightsPanel />} />
            <Route path="/alerts" element={<AlertsPanel />} />
          </Routes>
        </div>
      </div>
    </Router>
  );
}

export default App;