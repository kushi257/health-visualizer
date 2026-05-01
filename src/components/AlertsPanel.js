import React, { useEffect, useState } from 'react';
import axios from 'axios';

export default function AlertsPanel() {
  const [alerts, setAlerts] = useState([]);

  useEffect(() => {
    axios.get('http://127.0.0.1:5000/api/alerts')
      .then(r => setAlerts(r.data.alerts));
  }, []);

  return (
    <div>
      <p className="section-title">Health Alerts</p>
      <p className="section-subtitle">Anomalies and warnings detected in your health data</p>
      {alerts.length === 0 && (
        <div className="card" style={{ textAlign: 'center', padding: '40px' }}>
          <div style={{ fontSize: '32px' }}>✅</div>
          <div style={{ color: '#02c39a', marginTop: '12px', fontSize: '16px' }}>
            No active alerts. Your health data looks normal.
          </div>
        </div>
      )}
      {alerts.map((alert, i) => (
        <div key={i} className={`alert-card ${alert.severity}`}>
          <div className="alert-type">⚠️ {alert.type} — {alert.severity}</div>
          <div className="alert-message">{alert.message}</div>
          <div className="alert-action">🩺 {alert.action}</div>
        </div>
      ))}
    </div>
  );
}