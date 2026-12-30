from app import db
from datetime import datetime

class Report(db.Model):
    __tablename__ = 'reports'
    
    report_id = db.Column(db.Integer, primary_key=True)
    scan_id = db.Column(db.Integer, db.ForeignKey('scans.scan_id'))
    report_path = db.Column(db.Text, nullable=False)
    generated_by = db.Column(db.Integer, db.ForeignKey('users.user_id'))
    generated_at = db.Column(db.DateTime, default=datetime.utcnow)
    report_type = db.Column(db.String(20), default='pdf')
    
    def to_dict(self):
        return {
            'report_id': self.report_id,
            'scan_id': self.scan_id,
            'report_path': self.report_path,
            'generated_by': self.generated_by,
            'generated_at': self.generated_at.isoformat() if self.generated_at else None,
            'report_type': self.report_type
        }
    
    def __repr__(self):
        return f'<Report {self.report_id}>'