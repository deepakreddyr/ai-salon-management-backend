from datetime import datetime
from app.extensions import db
from sqlalchemy.dialects.postgresql import UUID
import uuid

class Customer(db.Model):
    __tablename__ = 'customers'
    
    id = db.Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    organization_id = db.Column(UUID(as_uuid=True), db.ForeignKey('organizations.id', ondelete='CASCADE'))
    name = db.Column(db.String(255))
    phone = db.Column(db.String(50), nullable=False)
    email = db.Column(db.String(255))
    preferred_staff_id = db.Column(UUID(as_uuid=True), db.ForeignKey('staff.id'))
    total_visits = db.Column(db.Integer, default=0)
    total_spent = db.Column(db.Numeric(10, 2), default=0)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
