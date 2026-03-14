from datetime import datetime
from app.extensions import db
from sqlalchemy.dialects.postgresql import UUID
import uuid

class Staff(db.Model):
    __tablename__ = 'staff'
    
    id = db.Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    store_id = db.Column(UUID(as_uuid=True), db.ForeignKey('stores.id', ondelete='CASCADE'))
    name = db.Column(db.String(255), nullable=False)
    role = db.Column(db.String(100))
    phone = db.Column(db.String(50))
    email = db.Column(db.String(255))
    is_active = db.Column(db.Boolean, default=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    availability = db.relationship('StaffAvailability', backref='staff', lazy=True)

class StaffAvailability(db.Model):
    __tablename__ = 'staff_availability'
    
    id = db.Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    staff_id = db.Column(UUID(as_uuid=True), db.ForeignKey('staff.id', ondelete='CASCADE'))
    weekday = db.Column(db.Integer) # 0-6
    start_time = db.Column(db.Time)
    end_time = db.Column(db.Time)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
