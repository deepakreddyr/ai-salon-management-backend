from datetime import datetime
from app.extensions import db
from sqlalchemy.dialects.postgresql import UUID
import uuid

class AnalyticsDaily(db.Model):
    __tablename__ = 'analytics_daily'
    
    id = db.Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    organization_id = db.Column(UUID(as_uuid=True), db.ForeignKey('organizations.id'))
    store_id = db.Column(UUID(as_uuid=True), db.ForeignKey('stores.id'))
    date = db.Column(db.Date)
    total_bookings = db.Column(db.Integer)
    total_revenue = db.Column(db.Numeric(10, 2))
    total_calls = db.Column(db.Integer)
    ai_bookings = db.Column(db.Integer)
    missed_calls_recovered = db.Column(db.Integer)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
