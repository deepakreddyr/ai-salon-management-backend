from datetime import datetime
from app.extensions import db
from sqlalchemy.dialects.postgresql import UUID
import uuid

class AIInsight(db.Model):
    __tablename__ = 'ai_insights'
    
    id = db.Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    organization_id = db.Column(UUID(as_uuid=True), db.ForeignKey('organizations.id'))
    insight_type = db.Column(db.String(100))
    insight_text = db.Column(db.Text)
    frequency = db.Column(db.Integer)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
