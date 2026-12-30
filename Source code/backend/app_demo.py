from flask import Flask, jsonify, request, send_file
from flask_cors import CORS
from flask_jwt_extended import JWTManager, create_access_token, jwt_required, get_jwt_identity
from werkzeug.security import generate_password_hash, check_password_hash
import os
from datetime import datetime, timedelta
import json
import cv2
import numpy as np
import matplotlib.cm as cm

# Create Flask app
app = Flask(__name__)
app.config['JWT_SECRET_KEY'] = 'demo-secret-key'
app.config['JWT_ACCESS_TOKEN_EXPIRES'] = timedelta(hours=24)

# Initialize extensions
jwt = JWTManager(app)
CORS(app)

# Demo data storage (in-memory)
demo_users = {
    'admin@gidiagnosis.com': {
        'user_id': 1,
        'name': 'System Admin',
        'email': 'admin@gidiagnosis.com',
        'password': generate_password_hash('admin123'),
        'role': 'admin',
        'is_active': True
    },
    'doctor@gidiagnosis.com': {
        'user_id': 2,
        'name': 'Dr. John Smith',
        'email': 'doctor@gidiagnosis.com',
        'password': generate_password_hash('doctor123'),
        'role': 'doctor',
        'is_active': True
    }
}

demo_scans = []
demo_predictions = []
scan_counter = 1
prediction_counter = 1

# Routes
@app.route('/api/health', methods=['GET'])
def health_check():
    return jsonify({
        'status': 'healthy',
        'service': 'GI Disease Detection API (Demo Mode)',
        'version': '1.0.0'
    }), 200

@app.route('/api/auth/login', methods=['POST'])
def login():
    try:
        data = request.get_json()
        email = data.get('email')
        password = data.get('password')
        
        if not email or not password:
            return jsonify({'error': 'Email and password required'}), 400
        
        user = demo_users.get(email)
        if not user or not check_password_hash(user['password'], password):
            return jsonify({'error': 'Invalid credentials'}), 401
        
        access_token = create_access_token(identity=user['user_id'])
        
        return jsonify({
            'access_token': access_token,
            'user': {
                'user_id': user['user_id'],
                'name': user['name'],
                'email': user['email'],
                'role': user['role']
            }
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/auth/profile', methods=['GET'])
@jwt_required()
def get_profile():
    try:
        current_user_id = get_jwt_identity()
        user = next((u for u in demo_users.values() if u['user_id'] == current_user_id), None)
        
        if not user:
            return jsonify({'error': 'User not found'}), 404
        
        return jsonify({
            'user': {
                'user_id': user['user_id'],
                'name': user['name'],
                'email': user['email'],
                'role': user['role']
            }
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/dashboard/stats', methods=['GET'])
@jwt_required()
def get_dashboard_stats():
    try:
        # Mock dashboard data
        return jsonify({
            'total_scans': len(demo_scans),
            'total_predictions': len(demo_predictions),
            'accuracy': 0.924,
            'disease_distribution': [
                {'disease': 'normal', 'count': 15},
                {'disease': 'polyps', 'count': 8},
                {'disease': 'ulcerative_colitis', 'count': 5},
                {'disease': 'esophagitis', 'count': 3}
            ],
            'recent_scans': demo_scans[-5:] if demo_scans else []
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/upload/file', methods=['POST'])
@jwt_required()
def upload_file():
    global scan_counter
    try:
        current_user_id = get_jwt_identity()
        
        if 'file' not in request.files:
            return jsonify({'error': 'No file provided'}), 400
        
        file = request.files['file']
        patient_name = request.form.get('patient_name', 'Demo Patient')
        
        # Create demo scan record
        scan = {
            'scan_id': scan_counter,
            'patient_id': scan_counter,
            'uploaded_by': current_user_id,
            'image_path': f'demo_uploads/{file.filename}',
            'scan_type': 'video' if file.filename.endswith(('.mp4', '.avi', '.mov')) else 'image',
            'file_size': 1024000,  # Mock size
            'status': 'uploaded',
            'uploaded_at': datetime.now().isoformat(),
            'patient_name': patient_name
        }
        
        demo_scans.append(scan)
        scan_counter += 1
        
        return jsonify({
            'message': 'File uploaded successfully',
            'scan_id': scan['scan_id'],
            'patient_id': scan['patient_id'],
            'file_path': scan['image_path'],
            'scan_type': scan['scan_type']
        }), 201
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/detection/analyze/<int:scan_id>', methods=['POST'])
@jwt_required()
def analyze_scan(scan_id):
    global prediction_counter
    try:
        # Find scan
        scan = next((s for s in demo_scans if s['scan_id'] == scan_id), None)
        if not scan:
            return jsonify({'error': 'Scan not found'}), 404
        
        # Update scan status
        scan['status'] = 'completed'
        
        # Create mock prediction
        import random
        diseases = [
            {'name': 'polyps', 'confidence': 0.85, 'severity': 4.2},
            {'name': 'ulcerative_colitis', 'confidence': 0.78, 'severity': 6.1},
            {'name': 'normal', 'confidence': 0.95, 'severity': 0.0},
            {'name': 'esophagitis', 'confidence': 0.72, 'severity': 3.8},
            {'name': 'hemorrhoids', 'confidence': 0.70, 'severity': 3.5},
            {'name': 'crohns_disease', 'confidence': 0.75, 'severity': 7.2},
            {'name': 'barretts_esophagus', 'confidence': 0.68, 'severity': 5.5},
            {'name': 'gastric_ulcers', 'confidence': 0.73, 'severity': 4.8},
            {'name': 'diverticulosis', 'confidence': 0.69, 'severity': 3.2}
        ]
        
        selected_disease = random.choice(diseases)
        
        prediction = {
            'prediction_id': prediction_counter,
            'scan_id': scan_id,
            'disease_name': selected_disease['name'],
            'confidence_score': selected_disease['confidence'],
            'severity': selected_disease['severity'],
            'bounding_box': {
                'x1': 100, 'y1': 100, 'x2': 300, 'y2': 300
            } if selected_disease['name'] != 'normal' else None,
            'predicted_at': datetime.now().isoformat()
        }
        
        demo_predictions.append(prediction)
        prediction_counter += 1
        
        return jsonify({
            'message': 'Analysis completed successfully',
            'scan_id': scan_id,
            'predictions': [prediction],
            'status': 'completed',
            'note': 'This is a demo prediction'
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/detection/results/<int:scan_id>', methods=['GET'])
@jwt_required()
def get_detection_results(scan_id):
    try:
        scan = next((s for s in demo_scans if s['scan_id'] == scan_id), None)
        if not scan:
            return jsonify({'error': 'Scan not found'}), 404
        
        predictions = [p for p in demo_predictions if p['scan_id'] == scan_id]
        
        # Add explanation data to predictions
        for pred in predictions:
            pred['explanation'] = {
                'explanation_id': pred['prediction_id'],
                'prediction_id': pred['prediction_id'],
                'heatmap_path': f"demo_reports/heatmap_{pred['prediction_id']}.jpg",
                'explanation_method': 'grad_cam',
                'created_at': datetime.now().isoformat()
            }
        
        return jsonify({
            'scan_id': scan_id,
            'scan_status': scan['status'],
            'predictions': predictions
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/detection/heatmap/<int:prediction_id>', methods=['GET'])
@jwt_required()
def get_heatmap(prediction_id):
    """Get heatmap image for a prediction"""
    try:
        from flask import send_file
        import cv2
        import numpy as np
        import matplotlib.cm as cm
        
        print(f"[DEMO] Generating heatmap for prediction_id: {prediction_id}")
        
        # Find prediction
        prediction = next((p for p in demo_predictions if p['prediction_id'] == prediction_id), None)
        if not prediction:
            return jsonify({'error': 'Prediction not found'}), 404
        
        # Create heatmap path
        heatmap_path = f"demo_reports/heatmap_{prediction_id}.jpg"
        
        # Check if heatmap already exists
        if not os.path.exists(heatmap_path):
            print(f"[DEMO] Generating new heatmap at: {heatmap_path}")
            
            # Create a demo heatmap image (640x640)
            height, width = 480, 640
            
            # Create mock original image (gray background)
            original_image = np.ones((height, width, 3), dtype=np.uint8) * 200
            
            # Add some mock medical image features
            cv2.circle(original_image, (320, 240), 80, (180, 180, 180), -1)
            cv2.ellipse(original_image, (320, 240), (100, 60), 0, 0, 360, (160, 160, 160), -1)
            
            # Create mock heatmap
            heatmap = np.zeros((height, width), dtype=np.float32)
            
            # Add attention area based on bounding box or center
            if prediction.get('bounding_box'):
                bbox = prediction['bounding_box']
                x1, y1 = int(bbox['x1'] * width / 640), int(bbox['y1'] * height / 640)
                x2, y2 = int(bbox['x2'] * width / 640), int(bbox['y2'] * height / 640)
                center_x, center_y = (x1 + x2) // 2, (y1 + y2) // 2
            else:
                center_x, center_y = width // 2, height // 2
            
            # Create gaussian-like heatmap
            for i in range(height):
                for j in range(width):
                    dist = np.sqrt((i - center_y)**2 + (j - center_x)**2)
                    heatmap[i, j] = prediction['confidence_score'] * np.exp(-dist/80)
            
            # Normalize heatmap
            if heatmap.max() > 0:
                heatmap = heatmap / heatmap.max()
            
            # Create colored heatmap using jet colormap
            heatmap_colored = cm.jet(heatmap)[:, :, :3]
            heatmap_colored = (heatmap_colored * 255).astype(np.uint8)
            
            # Create overlay
            overlay = cv2.addWeighted(original_image, 0.6, heatmap_colored, 0.4, 0)
            
            # Create side-by-side comparison
            comparison = np.hstack([original_image, heatmap_colored, overlay])
            
            # Add labels
            font = cv2.FONT_HERSHEY_SIMPLEX
            cv2.putText(comparison, 'Original', (10, 30), font, 0.7, (0, 0, 0), 2)
            cv2.putText(comparison, 'Heatmap', (width + 10, 30), font, 0.7, (0, 0, 0), 2)
            cv2.putText(comparison, 'Overlay', (width*2 + 10, 30), font, 0.7, (0, 0, 0), 2)
            
            # Save the comparison image
            os.makedirs('demo_reports', exist_ok=True)
            cv2.imwrite(heatmap_path, cv2.cvtColor(comparison, cv2.COLOR_RGB2BGR))
            
            print(f"[DEMO] Heatmap generated successfully")
        
        # Serve the heatmap image
        return send_file(heatmap_path, mimetype='image/jpeg')
        
    except Exception as e:
        print(f"[DEMO ERROR] {str(e)}")
        import traceback
        traceback.print_exc()
        return jsonify({'error': str(e)}), 500

@app.route('/api/upload/scans', methods=['GET'])
@jwt_required()
def get_scans():
    try:
        return jsonify({'scans': demo_scans}), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/reports/generate/<int:scan_id>', methods=['POST'])
@jwt_required()
def generate_report(scan_id):
    try:
        return jsonify({
            'message': 'Report generated successfully (demo)',
            'report_id': 1,
            'report_path': f'demo_report_{scan_id}.pdf'
        }), 201
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    # Create demo directories
    os.makedirs('demo_uploads', exist_ok=True)
    os.makedirs('demo_reports', exist_ok=True)
    
    print("=== GI Disease Detection System (Demo Mode) ===")
    print("Backend running at: http://localhost:5000")
    print("Demo credentials:")
    print("  Admin: admin@gidiagnosis.com / admin123")
    print("  Doctor: doctor@gidiagnosis.com / doctor123")
    print("=" * 50)
    
    app.run(host='0.0.0.0', port=5000, debug=True)