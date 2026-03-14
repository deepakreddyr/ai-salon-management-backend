from datetime import datetime
from app.extensions import db
from sqlalchemy.dialects.postgresql import UUID
import uuid

class Organization(db.Model):
    __tablename__ = 'organizations'
    
    id = db.Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    name = db.Column(db.String(255), nullable=False)
    owner_email = db.Column(db.String(255), unique=True, nullable=False)
    phone = db.Column(db.String(50))
    subscription_plan = db.Column(db.String(50), default='starter')
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    # Relationships
    users = db.relationship('User', backref='organization', lazy=True)
    stores = db.relationship('Store', backref='organization', lazy=True)
    services = db.relationship('Service', backref='organization', lazy=True)
    customers = db.relationship('Customer', backref='organization', lazy=True)

class User(db.Model):
    __tablename__ = 'users'
    
    # id matches Supabase auth.users.id
    id = db.Column(UUID(as_uuid=True), primary_key=True)
    organization_id = db.Column(UUID(as_uuid=True), db.ForeignKey('organizations.id', ondelete='CASCADE'))
    name = db.Column(db.String(255))
    email = db.Column(db.String(255), unique=True)
    role = db.Column(db.String(50), default='admin')
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
