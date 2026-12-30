# CloudGuard – System Architecture

## Architecture Diagram

```mermaid
flowchart TD
    A["CloudTrail JSON Logs"] --> B["FastAPI Backend"]
    B --> C["Log Processor"]
    C --> D["Security Analysis"]

    D --> E["Rule-Based Detection"]
    D --> F["Machine Learning Detection<br/>Isolation Forest"]

    E --> G["Alert Processing"]
    F --> G

    G --> H[("Neon PostgreSQL Database")]
    H --> I["REST API"]
    I --> J["React Security Dashboard"]

    J --> K["Security Alerts"]
    J --> L["Analytics & Charts"]

    subgraph Cloud Deployment
        J
        B
        H
    end
```

## Technology Stack

- **Frontend:** React, Vite, Recharts
- **Backend:** Python, FastAPI
- **Machine Learning:** Scikit-learn, Isolation Forest
- **Database:** PostgreSQL (Neon)
- **Frontend Hosting:** Vercel
- **Backend Hosting:** Render
- **Version Control:** Git and GitHub

## Detection Workflow

1. CloudTrail JSON logs are submitted to the backend.
2. The log processor extracts relevant event information.
3. Rule-based detection checks for suspicious AWS activities.
4. The Isolation Forest model identifies anomalous activity.
5. Generated alerts are stored in PostgreSQL.
6. The React dashboard retrieves and displays alerts and analytics.