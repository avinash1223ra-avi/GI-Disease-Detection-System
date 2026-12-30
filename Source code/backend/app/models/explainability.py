from app import db
from datetime import datetime

class Explainability(db.Model):
    __tablename__ = 'explainability'
    
    explanation_id = db.Column(db.Integer, primary_key=True)
    prediction_id = db.Column(db.Integer, db.ForeignKey('disease_predictions.prediction_id'))
    heatmap_path = db.Column(db.Text, nullable=False)
    explanation_method = db.Column(db.String(50), default='grad_cam')
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def to_dict(self):
        return {
            'explanation_id': self.explanation_id,
            'prediction_id': self.prediction_id,
            'heatmap_path': self.heatmap_path,
            'explanation_method': self.explanation_method,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }
    
    def __repr__(self):
        return f'<Explainability {self.explanation_id}>'