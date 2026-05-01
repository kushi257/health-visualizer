import React, { useEffect, useState } from 'react';
import axios from 'axios';
import {
  LineChart, Line, BarChart, Bar,
  XAxis, YAxis, CartesianGrid, Tooltip,
  ResponsiveContainer
} from 'recharts';

const API = 'http://127.0.0.1:5000/api';

export default function Dashboard() {
  const [dashboard, setDashboard] = useState(null);
  const [stepsData, setStepsData] = useState([]);
  const [hrData, setHrData] = useState([]);
  const [sleepData, setSleepData] = useState([]);
  const [caloriesData, setCaloriesData] = useState([]);
  const [error, setError] = useState(null);

  useEffect(() => {
    axios.get(`${API}/dashboard`)
      .then(r => setDashboard(r.data))
      .catch(err => setError('Dashboard API failed: ' + err.message));

    axios.get(`${API}/charts/steps`)
      .then(r => setStepsData(r.data.labels.map((l, i) => ({ date: l, steps: r.data.values[i] }))))
      .catch(err => console.error('Steps chart error:', err));

    axios.get(`${API}/charts/heartrate`)
      .then(r => setHrData(r.data.labels.map((l, i) => ({ time: l, bpm: r.data.values[i] }))))
      .catch(err => console.error('Heartrate chart error:', err));

    axios.get(`${API}/charts/sleep`)
      .then(r => setSleepData(r.data.labels.map((l, i) => ({ date: l, hours: r.data.values[i] }))))
      .catch(err => console.error('Sleep chart error:', err));

    axios.get(`${API}/charts/calories`)
      .then(r => setCaloriesData(r.data.labels.map((l, i) => ({ date: l, calories: r.data.values[i] }))))
      .catch(err => console.error('Calories chart error:', err));
  }, []);

  if (error) return (
    <div className="loading" style={{ color: '#e05252' }}>
      ❌ {error} — Make sure your Flask backend is running on port 5000.
    </div>
  );

  if (!dashboard) return <div className="loading">⏳ Loading dashboard...</div>;

  return (
    <div>
      <p className="section-title">Health Dashboard</p>
      <p className="section-subtitle">Your personal health overview powered by AI</p>

      <div className="health-score-card">
        <div className="score-number">{dashboard.health_score}</div>
        <div className="score-label">Overall Health Score / 100</div>
        <div className={`risk-badge risk-${dashboard.risk_level}`}>
          {dashboard.risk_level} Risk
        </div>
      </div>

      <div className="cards-row">
        <div className="card">
          <div className="card-label">Avg Daily Steps</div>
          <div className="card-value">{dashboard.activity.avg_steps.toLocaleString()}</div>
          <div className="card-unit">steps / day</div>
        </div>
        <div className="card">
          <div className="card-label">Avg Sleep</div>
          <div className="card-value">{dashboard.sleep.avg_hours_asleep}</div>
          <div className="card-unit">hours / night</div>
        </div>
        <div className="card">
          <div className="card-label">Resting Heart Rate</div>
          <div className="card-value">{dashboard.heart_rate.resting_hr}</div>
          <div className="card-unit">bpm</div>
        </div>
        <div className="card">
          <div className="card-label">Avg Calories Burned</div>
          <div className="card-value">{dashboard.activity.avg_calories.toLocaleString()}</div>
          <div className="card-unit">kcal / day</div>
        </div>
      </div>

      <div className="charts-grid">
        <div className="chart-card">
          <div className="chart-title">Daily Steps — Last 7 Days</div>
          <ResponsiveContainer width="100%" height={220}>
            <BarChart data={stepsData}>
              <CartesianGrid strokeDasharray="3 3" stroke="#1e3a5f" />
              <XAxis dataKey="date" tick={{ fill: '#64748b', fontSize: 11 }} />
              <YAxis tick={{ fill: '#64748b', fontSize: 11 }} />
              <Tooltip contentStyle={{ backgroundColor: '#112240', border: '1px solid #028090' }} />
              <Bar dataKey="steps" fill="#02c39a" radius={[4, 4, 0, 0]} />
            </BarChart>
          </ResponsiveContainer>
        </div>

        <div className="chart-card">
          <div className="chart-title">Heart Rate — Last 24 Hours</div>
          <ResponsiveContainer width="100%" height={220}>
            <LineChart data={hrData}>
              <CartesianGrid strokeDasharray="3 3" stroke="#1e3a5f" />
              <XAxis dataKey="time" tick={{ fill: '#64748b', fontSize: 11 }} />
              <YAxis tick={{ fill: '#64748b', fontSize: 11 }} />
              <Tooltip contentStyle={{ backgroundColor: '#112240', border: '1px solid #028090' }} />
              <Line type="monotone" dataKey="bpm" stroke="#f4a261" strokeWidth={2} dot={false} />
            </LineChart>
          </ResponsiveContainer>
        </div>

        <div className="chart-card">
          <div className="chart-title">Sleep Duration — Last 7 Days</div>
          <ResponsiveContainer width="100%" height={220}>
            <BarChart data={sleepData}>
              <CartesianGrid strokeDasharray="3 3" stroke="#1e3a5f" />
              <XAxis dataKey="date" tick={{ fill: '#64748b', fontSize: 11 }} />
              <YAxis tick={{ fill: '#64748b', fontSize: 11 }} />
              <Tooltip contentStyle={{ backgroundColor: '#112240', border: '1px solid #028090' }} />
              <Bar dataKey="hours" fill="#028090" radius={[4, 4, 0, 0]} />
            </BarChart>
          </ResponsiveContainer>
        </div>

        <div className="chart-card">
          <div className="chart-title">Calories Burned — Last 7 Days</div>
          <ResponsiveContainer width="100%" height={220}>
            <LineChart data={caloriesData}>
              <CartesianGrid strokeDasharray="3 3" stroke="#1e3a5f" />
              <XAxis dataKey="date" tick={{ fill: '#64748b', fontSize: 11 }} />
              <YAxis tick={{ fill: '#64748b', fontSize: 11 }} />
              <Tooltip contentStyle={{ backgroundColor: '#112240', border: '1px solid #028090' }} />
              <Line type="monotone" dataKey="calories" stroke="#02c39a" strokeWidth={2} dot={false} />
            </LineChart>
          </ResponsiveContainer>
        </div>
      </div>
    </div>
  );
}