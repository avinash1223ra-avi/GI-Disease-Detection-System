from app import db
from datetime import datetime

class DiseasePrediction(db.Model):
    __tablename__ = 'disease_predictions'
    
    prediction_id = db.Column(db.Integer, primary_key=True)
    scan_id = db.Column(db.Integer, db.ForeignKey('scans.scan_id'))
    disease_name = db.Column(db.String(100), nullable=False)
    confidence_score = db.Column(db.Float)
    severity = db.Column(db.Float)
    bounding_box = db.Column(db.JSON)
    predicted_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relationships
    explanations = db.relationship('Explainability', backref='prediction', lazy=True)
    
    def to_dict(self):
        return {
            'prediction_id': self.prediction_id,
            'scan_id': self.scan_id,
            'disease_name': self.disease_name,
            'confidence_score': self.confidence_score,
            'severity': self.severity,
            'bounding_box': self.bounding_box,
            'predicted_at': self.predicted_at.isoformat() if self.predicted_at else None
        }
    
    def __repr__(self):
        return f'<DiseasePrediction {self.disease_name}>'