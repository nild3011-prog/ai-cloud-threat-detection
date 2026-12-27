import { useEffect, useState, useCallback } from 'react'
import './App.css'
import {
  PieChart,
  Pie,
  Cell,
  Tooltip,
  ResponsiveContainer,
  Legend,
  LineChart,
  Line,
  XAxis,
  YAxis,
  CartesianGrid
} from 'recharts'

const API_URL = (import.meta.env.VITE_API_URL || '/api').replace(/\/$/, '')

function App() {
  const [alerts, setAlerts] = useState([])
  const [total, setTotal] = useState(0)
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState('')
  const [searchIP, setSearchIP] = useState('')
  const [severityFilter, setSeverityFilter] = useState('ALL')
  const [methodFilter, setMethodFilter] = useState('ALL')
  const [lastUpdated, setLastUpdated] = useState(null)
  const [selectedAlert, setSelectedAlert] = useState(null)
  const [fromDate, setFromDate] = useState('')
  const [toDate, setToDate] = useState('')

  const fetchAlerts = useCallback(async () => {
    try {
      const response = await fetch(`${API_URL}/alerts`)

      if (!response.ok) {
        throw new Error('Failed to fetch security alerts')
      }

      const data = await response.json()

      setAlerts(data.alerts)
      setTotal(data.total)
      setError('')
      setLastUpdated(new Date())
    } catch (err) {
      setError(err.message)
    } finally {
      setLoading(false)
    }
  }, [])

  useEffect(() => {
    fetchAlerts()

    const interval = setInterval(fetchAlerts, 15000)

    return () => clearInterval(interval)
  }, [fetchAlerts])

  const filteredAlerts = alerts.filter((alert) => {
  const alertDate = new Date(alert.created_at)
  const year = alertDate.getFullYear()
  const month = String(alertDate.getMonth() + 1).padStart(2, '0')
  const day = String(alertDate.getDate()).padStart(2, '0')
  const date = `${year}-${month}-${day}`

  const afterStart = !fromDate || date >= fromDate
  const beforeEnd = !toDate || date <= toDate

  return afterStart && beforeEnd
})

  const highAlerts = filteredAlerts.filter(
    alert => alert.severity === 'HIGH'
  ).length

  const mediumAlerts = filteredAlerts.filter(
    alert => alert.severity === 'MEDIUM'
  ).length

  const lowAlerts = filteredAlerts.filter(
    alert => alert.severity === 'LOW'
  ).length




  const severityData = [
    {
      name: 'High',
      value: filteredAlerts.filter(a => a.severity === 'HIGH').length
    },
    {
      name: 'Medium',
      value: filteredAlerts.filter(a => a.severity === 'MEDIUM').length
    },
    {
      name: 'Low',
      value: filteredAlerts.filter(a => a.severity === 'LOW').length
    },
    {
      name: 'Review Required',
      value: filteredAlerts.filter(a => a.severity === 'REVIEW_REQUIRED').length
    }
  ].filter(item => item.value > 0)

  const detectionData = [
  {
    name: 'Rule Based',
    value: filteredAlerts.filter(
      a => a.detection_method === 'RULE_BASED'
    ).length
  },
  {
    name: 'Machine Learning',
    value: filteredAlerts.filter(
      a => a.detection_method === 'MACHINE_LEARNING'
    ).length
  }
].filter(item => item.value > 0)

  const timelineData = Object.values(
    filteredAlerts.reduce((groups, alert) => {
      const date = new Date(alert.created_at).toLocaleDateString('en-IN')

      if (!groups[date]) {
        groups[date] = { date, total: 0 }
      }

      groups[date].total += 1

      return groups
    }, {})
  )
  

  return (
    <>
 
    <div className="dashboard">
      <aside className="sidebar">
        <h2>☁ CloudGuard</h2>

        <p className="menu-title">MAIN MENU</p>
        <a className="active">▦ Dashboard</a>
        <a>⚠ Security Alerts</a>
        <a>⌕ Threat Analysis</a>
        <a>◷ Activity Logs</a>

        <div className="sidebar-bottom">
          <p>AI-Powered Security</p>
          <small>Cloud Threat Detection</small>
        </div>
      </aside>

      <main className="main-content">
        <div className="date-filter">
          <div>
            <label>From Date</label>
            <input
              type="date"
              value={fromDate}
              onChange={(e) => setFromDate(e.target.value)}
            />
          </div>

          <div>
            <label>To Date</label>
            <input
              type="date"
              value={toDate}
              onChange={(e) => setToDate(e.target.value)}
            />
          </div>

          <button
            onClick={() => {
              setFromDate('')
              setToDate('')
            }}
          >
            Clear Dates
          </button>
        </div>
       <header className="topbar">
          <div>
            <h1>Security Dashboard</h1>
            <p>Monitor your cloud security environment</p>
          </div>

          <div className="refresh-section">
            <button onClick={fetchAlerts}>
              ↻ Refresh
            </button>

            <span>
              Last updated:{' '}
              {lastUpdated
                ? lastUpdated.toLocaleTimeString()
                : 'Waiting...'}
            </span>

            <span className="status">● API Connected</span>
          </div>
        </header>

        <section className="welcome">
          <h2>Cloud Security Overview</h2>
          <p>Intelligent cloud threat detection and monitoring</p>
        </section>

        <section className="stats">
          <div className="stat-card">
            <p>Total Alerts</p>
            <h2>{total}</h2>
            <small>Stored security alerts</small>
          </div>

          <div className="stat-card">
            <p>High Severity</p>
            <h2>{highAlerts}</h2>
            <small>High-risk events</small>
          </div>

          <div className="stat-card">
            <p>Medium Severity</p>
            <h2>{mediumAlerts}</h2>
            <small>Suspicious activities</small>
          </div>

          <div className="stat-card">
            <p>Low Severity</p>
            <h2>{lowAlerts}</h2>
            <small>Low-risk events</small>
          </div>
        </section>

        <div className="analytics-section">
          <h2>Security Analytics</h2>

          <div className="chart-card">
            <h3>Alerts by Severity</h3>

            {severityData.length > 0 ? (
              <ResponsiveContainer width="100%" height={280}>
                <PieChart>
                  <Pie
                    data={severityData}
                    dataKey="value"
                    nameKey="name"
                    cx="50%"
                    cy="50%"
                    outerRadius={90}
                    label
                  >
                    {severityData.map((entry, index) => (
                      <Cell
                        key={`cell-${index}`}
                        fill={['#ef4444', '#f59e0b', '#22c55e', '#8b5cf6'][index]}
                      />
                    ))}
                  </Pie>

                  <Tooltip />
                  <Legend />
                </PieChart>
              </ResponsiveContainer>
            ) : (
              <p>No alert data available.</p>
            )}
          </div>
          <div className="chart-card">
            <h3>Alerts by Detection Method</h3>

            {detectionData.length > 0 ? (
              <ResponsiveContainer width="100%" height={280}>
                <PieChart>
                  <Pie
                    data={detectionData}
                    dataKey="value"
                    nameKey="name"
                    cx="50%"
                    cy="50%"
                    outerRadius={90}
                    label
                  >
                    {detectionData.map((entry, index) => (
                      <Cell
                        key={`method-${index}`}
                        fill={['#3b82f6', '#8b5cf6'][index]}
                      />
                    ))}
                  </Pie>

                  <Tooltip />
                  <Legend />
                </PieChart>
              </ResponsiveContainer>
            ) : (
              <p>No detection data available.</p>
            )}
          </div>
          <div className="chart-card">
            <h3>Alert Activity Timeline</h3>

            <ResponsiveContainer width="100%" height={280}>
              <LineChart data={timelineData}>
                <CartesianGrid strokeDasharray="3 3" />
                <XAxis dataKey="date" />
                <YAxis allowDecimals={false} />
                <Tooltip />
                <Line
                  type="monotone"
                  dataKey="total"
                  name="Total Alerts"
                  stroke="#3b82f6"
                  strokeWidth={3}
                  activeDot={{ r: 7 }}
                />
              </LineChart>
            </ResponsiveContainer>
          </div>
        </div>

        <section className="panel">
          <div className="panel-header">
            <h2>Recent Security Alerts</h2>
            <span>{total} alerts found</span>
          </div>

          {loading && <p>Loading security alerts...</p>}

          {error && (
            <p className="error-message">
              API Error: {error}
            </p>
          )}

          {!loading && !error && alerts.length === 0 && (
            <p>No security alerts found.</p>
          )}

          <div className="filters">
            <input
              type="text"
              placeholder="Search by Source IP..."
              value={searchIP}
              onChange={(e) => setSearchIP(e.target.value)}
            />

            <select
              value={severityFilter}
              onChange={(e) => setSeverityFilter(e.target.value)}
            >
              <option value="ALL">All Severities</option>
              <option value="HIGH">High</option>
              <option value="MEDIUM">Medium</option>
              <option value="LOW">Low</option>
              <option value="REVIEW_REQUIRED">Review Required</option>
            </select>

            <select
              value={methodFilter}
              onChange={(e) => setMethodFilter(e.target.value)}
            >
              <option value="ALL">All Detection Methods</option>
              <option value="RULE_BASED">Rule Based</option>
              <option value="MACHINE_LEARNING">Machine Learning</option>
            </select>
          </div>

          {!loading && !error && alerts.length > 0 && (
            <div className="table-container">
              <table>
                <thead>
                  <tr>
                    <th>ID</th>
                    <th>Alert Type</th>
                    <th>Source IP</th>
                    <th>Detection</th>
                    <th>Severity</th>
                    <th>Risk Score</th>
                  </tr>
                </thead>

                <tbody>
                  {filteredAlerts.map((alert) => (
                    <tr
                      key={alert.id}
                      onClick={() => setSelectedAlert(alert)}
                      className="alert-row"
                    >
                      <td>{alert.id}</td>
                      <td>{alert.alert_type}</td>
                      <td>{alert.source_ip}</td>
                      <td>{alert.detection_method}</td>
                      <td>
                        <span className={`severity ${alert.severity.toLowerCase()}`}>
                          {alert.severity}
                        </span>
                      </td>
                      <td>
                        {alert.risk_score ?? alert.anomaly_score ?? 'N/A'}
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>

              {selectedAlert && (
                <div className="alert-modal-overlay">
                  <div className="alert-modal">
                    <div className="modal-header">
                      <h2>Alert Details</h2>
                      <button onClick={() => setSelectedAlert(null)}>
                        ✕
                      </button>
                    </div>

                    <div className="modal-details">
                      <p><strong>Alert ID:</strong> {selectedAlert.id}</p>
                      <p><strong>Alert Type:</strong> {selectedAlert.alert_type}</p>
                      <p><strong>Source IP:</strong> {selectedAlert.source_ip}</p>
                      <p><strong>Detection Method:</strong> {selectedAlert.detection_method}</p>
                      <p><strong>Severity:</strong> {selectedAlert.severity}</p>
                      <p><strong>Risk Score:</strong> {selectedAlert.risk_score ?? 'N/A'}</p>
                      <p><strong>Anomaly Score:</strong> {selectedAlert.anomaly_score ?? 'N/A'}</p>
                      <p><strong>Description:</strong> {selectedAlert.description}</p>
                      <p>
                        <strong>Created At:</strong>{' '}
                        {new Date(selectedAlert.created_at).toLocaleString()}
                      </p>
                    </div>
                  </div>
                </div>
              )}
            </div>
          )}
        </section>

        <footer>
          AI-Powered Cloud Security Threat Detection Platform
        </footer>
      </main>
    </div>
      </>
  )
  
}

export default App
