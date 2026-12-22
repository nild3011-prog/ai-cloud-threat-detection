
from sqlalchemy import Column, Integer, String, Float, DateTime, Text
from sqlalchemy.sql import func

from backend.database import Base


class SecurityAlert(Base):

    __tablename__ = "security_alerts"

    id = Column(Integer, primary_key=True, index=True)

    source_ip = Column(String(45), nullable=False)

    alert_type = Column(String(100), nullable=False)

    detection_method = Column(String(50), nullable=False)

    severity = Column(String(20), nullable=False)

    risk_score = Column(Integer, nullable=True)

    anomaly_score = Column(Float, nullable=True)

    description = Column(Text, nullable=True)

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )
