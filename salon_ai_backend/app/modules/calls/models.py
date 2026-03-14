from datetime import datetime
from app.extensions import db
from sqlalchemy.dialects.postgresql import UUID
import uuid

class CallSession(db.Model):
    __tablename__ = 'call_sessions'
    
    id = db.Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    organization_id = db.Column(UUID(as_uuid=True), db.ForeignKey('organizations.id'))
    store_id = db.Column(UUID(as_uuid=True), db.ForeignKey('stores.id'))
    phone = db.Column(db.String(50))
    session_status = db.Column(db.String(50))
    started_at = db.Column(db.DateTime, default=datetime.utcnow)
    ended_at = db.Column(db.DateTime)

class CallLog(db.Model):
    __tablename__ = 'call_logs'
    
    id = db.Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    session_id = db.Column(UUID(as_uuid=True), db.ForeignKey('call_sessions.id', ondelete='CASCADE'))
    organization_id = db.Column(UUID(as_uuid=True), db.ForeignKey('organizations.id'))
    store_id = db.Column(UUID(as_uuid=True), db.ForeignKey('stores.id'))
    customer_id = db.Column(UUID(as_uuid=True), db.ForeignKey('customers.id'))
    phone = db.Column(db.String(50))
    call_duration = db.Column(db.Integer)
    call_status = db.Column(db.String(50))
    booking_created = db.Column(db.Boolean, default=False)
    recording_url = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

class CallTranscript(db.Model):
    __tablename__ = 'call_transcripts'
    
    id = db.Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    call_id = db.Column(UUID(as_uuid=True), db.ForeignKey('call_logs.id', ondelete='CASCADE'))
    transcript = db.Column(db.Text)
    summary = db.Column(db.Text)
    detected_intent = db.Column(db.String(100))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

class ConversationMessage(db.Model):
    __tablename__ = 'conversation_messages'
    
    id = db.Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    session_id = db.Column(UUID(as_uuid=True), db.ForeignKey('call_sessions.id', ondelete='CASCADE'))
    role = db.Column(db.String(50)) # assistant, user
    message = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
