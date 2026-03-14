from datetime import datetime
from app.extensions import db
from sqlalchemy.dialects.postgresql import UUID
import uuid

class Booking(db.Model):
    __tablename__ = 'bookings'
    
    id = db.Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    organization_id = db.Column(UUID(as_uuid=True), db.ForeignKey('organizations.id'))
    store_id = db.Column(UUID(as_uuid=True), db.ForeignKey('stores.id'))
    customer_id = db.Column(UUID(as_uuid=True), db.ForeignKey('customers.id'))
    staff_id = db.Column(UUID(as_uuid=True), db.ForeignKey('staff.id'))
    service_id = db.Column(UUID(as_uuid=True), db.ForeignKey('services.id'))

    booking_time = db.Column(db.DateTime, nullable=False)
    status = db.Column(db.String(50), default='confirmed')
    source = db.Column(db.String(50))
    notes = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

class Review(db.Model):
    __tablename__ = 'reviews'
    
    id = db.Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    booking_id = db.Column(UUID(as_uuid=True), db.ForeignKey('bookings.id'))
    customer_id = db.Column(UUID(as_uuid=True), db.ForeignKey('customers.id'))
    rating = db.Column(db.Integer)
    comment = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
