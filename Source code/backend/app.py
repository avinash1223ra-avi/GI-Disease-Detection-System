from app import create_app, db
from flask import jsonify
import os

# Create Flask application
app = create_app(os.getenv('FLASK_ENV', 'development'))

# Health check endpoint
@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint for monitoring"""
    return jsonify({
        'status': 'healthy',
        'service': 'GI Disease Detection API',
        'version': '1.0.0'
    }), 200

# Create database tables
@app.before_first_request
def create_tables():
    """Create database tables on first request"""
    db.create_all()

if __name__ == '__main__':
    # Ensure upload directories exist
    os.makedirs('uploads', exist_ok=True)
    os.makedirs('reports', exist_ok=True)
    os.makedirs('ai-model/models', exist_ok=True)
    
    # Run the application
    app.run(
        host='0.0.0.0',
        port=int(os.environ.get('PORT', 5000)),
        debug=os.getenv('FLASK_ENV') == 'development'
    )