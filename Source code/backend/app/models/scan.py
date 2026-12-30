from app import db
from datetime import datetime

class Scan(db.Model):
    __tablename__ = 'scans'
    
    scan_id = db.Column(db.Integer, primary_key=True)
    patient_id = db.Column(db.Integer, db.ForeignKey('patients.patient_id'))
    uploaded_by = db.Column(db.Integer, db.ForeignKey('users.user_id'))
    image_path = db.Column(db.Text, nullable=False)
    scan_type = db.Column(db.String(20))
    file_size = db.Column(db.Integer)
    status = db.Column(db.String(20), default='pending')
    uploaded_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relationships
    predictions = db.relationship('DiseasePrediction', backref='scan', lazy=True)
    reports = db.relationship('Report', backref='scan', lazy=True)
    
    def to_dict(self):
        return {
            'scan_id': self.scan_id,
            'patient_id': self.patient_id,
            'uploaded_by': self.uploaded_by,
            'image_path': self.image_path,
            'scan_type': self.scan_type,
            'file_size': self.file_size,
            'status': self.status,
            'uploaded_at': self.uploaded_at.isoformat() if self.uploaded_at else None
        }
    
    def __repr__(self):
        return f'<Scan {self.scan_id}>'