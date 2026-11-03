from datetime import datetime, UTC
from app import db

class FlightAnalysis(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    created_at = db.Column(db.DateTime(timezone=True), default=lambda: datetime.now(UTC), nullable=False)
    measurements = db.relationship("Measurement", backref="flight_analysis", lazy=True, cascade="all, delete-orphan")

class Measurement(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    flight_analysis_id = db.Column(db.Integer, db.ForeignKey("flight_analysis.id"), nullable=False)
    time_s = db.Column(db.Float, nullable=False)
    altitude_m = db.Column(db.Float, nullable=False)
    velocity_m_s = db.Column(db.Float, nullable=False)
    temperature_c = db.Column(db.Float, nullable=False)
    pressure_hpa = db.Column(db.Float, nullable=False)
    