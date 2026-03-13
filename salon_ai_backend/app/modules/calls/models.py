from datetime import datetime
from app.extensions import db

class CallLog(db.Model):
    __tablename__ = 'call_logs'
    
    id = db.Column(db.String(36), primary_key=True)
    customer_id = db.Column(db.String(36))
    store_id = db.Column(db.String(36), nullable=False)
    duration = db.Column(db.Integer) # in seconds
    summary = db.Column(db.Text)
    booking_created = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

class CallTranscript(db.Model):
    __tablename__ = 'call_transcripts'
    
    id = db.Column(db.String(36), primary_key=True)
    call_log_id = db.Column(db.String(36), nullable=False)
    transcript_text = db.Column(db.Text, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
