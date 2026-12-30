from app import db

class DiseaseCategory(db.Model):
    __tablename__ = 'disease_categories'
    
    category_id = db.Column(db.Integer, primary_key=True)
    disease_name = db.Column(db.String(100), unique=True, nullable=False)
    description = db.Column(db.Text)
    severity_range = db.Column(db.String(20))
    treatment_notes = db.Column(db.Text)
    
    def to_dict(self):
        return {
            'category_id': self.category_id,
            'disease_name': self.disease_name,
            'description': self.description,
            'severity_range': self.severity_range,
            'treatment_notes': self.treatment_notes
        }
    
    def __repr__(self):
        return f'<DiseaseCategory {self.disease_name}>'