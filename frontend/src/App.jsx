import { useEffect, useState, useCallback } from 'react'
import './App.css'

const API_URL = 'http://127.0.0.1:8000'

function App() {
  const [alerts, setAlerts] = useState([])
  const [total, setTotal] = useState(0)
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState('')
  const [searchIP, setSearchIP] = useState('')
  const [severityFilter, setSeverityFilter] = useState('ALL')
  const [methodFilter, setMethodFilter] = useState('ALL')
  const [lastUpdated, setLastUpdated] = useState(null)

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

  const highAlerts = alerts.filter(
    alert => alert.severity === 'HIGH'
  ).length

  const mediumAlerts = alerts.filter(
    alert => alert.severity === 'MEDIUM'
  ).length

  const lowAlerts = alerts.filter(
    alert => alert.severity === 'LOW'
  ).length

  const filteredAlerts = alerts.filter(alert => {
  const matchesIP = alert.source_ip
    .toLowerCase()
    .includes(searchIP.toLowerCase())

  const matchesSeverity =
    severityFilter === 'ALL' ||
    alert.severity === severityFilter

  const matchesMethod =
    methodFilter === 'ALL' ||
    alert.detection_method === methodFilter

  return matchesIP && matchesSeverity && matchesMethod
})
  

  return (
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
                    <tr key={alert.id}>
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
            </div>
          )}
        </section>

        <footer>
          AI-Powered Cloud Security Threat Detection Platform
        </footer>
      </main>
    </div>
  )
}

export default App
