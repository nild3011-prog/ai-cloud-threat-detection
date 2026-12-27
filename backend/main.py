from fastapi import Query
from fastapi.middleware.cors import CORSMiddleware
from fastapi import FastAPI, HTTPException
from pathlib import Path
from sqlalchemy.orm import Session
from contextlib import asynccontextmanager
import tempfile
import json
import os
import logging

from backend.threat_detection import run_threat_detection
from backend.database import Base, engine, SessionLocal
from backend.models import SecurityAlert

logger = logging.getLogger(__name__)

@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind=engine)
    yield


app = FastAPI(
    title="AI Cloud Security Threat Detection API",
    description="API for detecting suspicious cloud activity",
    version="1.0.0",
    lifespan=lifespan
)

allowed_origins = os.getenv(
    "ALLOWED_ORIGINS",
    "http://localhost:5173"
).split(",")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        origin.strip()
        for origin in allowed_origins
        if origin.strip()
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {
        "message": "AI Cloud Security Threat Detection API",
        "status": "running"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }


@app.post("/analyze")
def analyze_logs(log_data: dict):

    if not isinstance(log_data.get("Records"), list):
        raise HTTPException(
            status_code=400,
            detail="Invalid CloudTrail format."
        )

    temp_path = None
    db: Session = SessionLocal()

    try:
        with tempfile.NamedTemporaryFile(
            mode="w",
            suffix=".json",
            encoding="utf-8",
            delete=False
        ) as temp_file:

            json.dump(log_data, temp_file)
            temp_path = Path(temp_file.name)

        report = run_threat_detection(str(temp_path))

        # Save rule-based alerts
        for alert in report["rule_alerts"]:
            db.add(
                SecurityAlert(
                    source_ip=alert["source_ip"],
                    alert_type=alert["alert_type"],
                    detection_method="RULE_BASED",
                    severity=alert["severity"],
                    risk_score=alert["risk_score"],
                    description=alert["description"]
                )
            )

        # Save ML-based alerts
        for alert in report["ml_alerts"]:
            db.add(
                SecurityAlert(
                    source_ip=alert["source_ip"],
                    alert_type="ML Anomaly Detection",
                    detection_method="MACHINE_LEARNING",
                    severity="REVIEW_REQUIRED",
                    anomaly_score=alert["anomaly_score"],
                    description=(
                        "Unusual cloud activity detected by "
                        "the Isolation Forest model."
                    )
                )
            )

        db.commit()

        return {
            **report,
            "database_status": "Alerts saved successfully"
        }

    except Exception as error:
        logger.exception("Log analysis or database storage failed")
        db.rollback()
        raise HTTPException(
        status_code=500,
        detail="Log analysis or database storage failed."
    ) from error
    finally:
        db.close()

        if temp_path and temp_path.exists():
            temp_path.unlink()


@app.get("/alerts")
def get_alerts(
    severity: str = None,
    source_ip: str = None,
    limit: int = Query(default=100, ge=1, le=500),
    offset: int = Query(default=0, ge=0)
):
    db: Session = SessionLocal()

    try:
        query = db.query(SecurityAlert)

        # Filter alerts by severity
        if severity:
            query = query.filter(
                SecurityAlert.severity == severity.upper()
            )

        # Filter alerts by source IP
        if source_ip:
            query = query.filter(
                SecurityAlert.source_ip == source_ip
            )

        total = query.count()

        alerts = (
            query.order_by(SecurityAlert.id.desc())
            .offset(offset)
            .limit(limit)
            .all()
        )

        return {
            "total": total,
            "alerts": [
                {
                    "id": alert.id,
                    "source_ip": alert.source_ip,
                    "alert_type": alert.alert_type,
                    "detection_method": alert.detection_method,
                    "severity": alert.severity,
                    "risk_score": alert.risk_score,
                    "anomaly_score": alert.anomaly_score,
                    "description": alert.description,
                    "created_at": alert.created_at
                }
                for alert in alerts
            ]
        }

    finally:
        db.close()