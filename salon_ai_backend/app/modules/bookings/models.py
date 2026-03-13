from datetime import datetime
from app.extensions import db

class Booking(db.Model):
    __tablename__ = 'bookings'
    
    id = db.Column(db.String(36), primary_key=True)
    customer_id = db.Column(db.String(36), nullable=False)
    service_id = db.Column(db.String(36), nullable=False)
    staff_id = db.Column(db.String(36))
    store_id = db.Column(db.String(36), nullable=False)
    start_time = db.Column(db.DateTime, nullable=False)
    end_time = db.Column(db.DateTime, nullable=False)
    status = db.Column(db.String(20), default='pending') # pending, confirmed, cancelled, completed
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # TODO: Add relationships
