from datetime import datetime
from app.extensions import db
from sqlalchemy.dialects.postgresql import UUID
import uuid

class Store(db.Model):
    __tablename__ = 'stores'
    
    id = db.Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    organization_id = db.Column(UUID(as_uuid=True), db.ForeignKey('organizations.id', ondelete='CASCADE'))
    name = db.Column(db.String(255), nullable=False)
    address = db.Column(db.Text)
    city = db.Column(db.String(100))
    state = db.Column(db.String(100))
    country = db.Column(db.String(100))
    phone = db.Column(db.String(50))
    opening_time = db.Column(db.Time)
    closing_time = db.Column(db.Time)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    # Relationships
    staff = db.relationship('Staff', backref='store', lazy=True)
