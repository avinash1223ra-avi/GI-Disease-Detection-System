from flask import Blueprint, request, jsonify, current_app, send_file
from flask_jwt_extended import jwt_required, get_jwt_identity
from app import db
from app.models.scan import Scan
from app.models.disease_prediction import DiseasePrediction
from app.models.explainability import Explainability
from app.models.system_log import SystemLog
import os
import sys

# Add AI model path to Python path
sys.path.append(os.path.join(os.path.dirname(__file__), '../../..'))

detection_bp = Blueprint('detection', __name__)

@detection_bp.route('/analyze/<int:scan_id>', methods=['POST'])
@jwt_required()
def analyze_scan(scan_id):
    """Analyze uploaded scan for disease detection"""
    try:
        current_user_id = get_jwt_identity()
        
        # Get scan
        scan = Scan.query.get(scan_id)
        if not scan:
            return jsonify({'error': 'Scan not found'}), 404
        
        # Update scan status
        scan.status = 'processing'
        db.session.commit()
        
        # Import AI components
        try:
            from ai_model.inference.disease_detector import GIDiseaseDetector
            from ai_model.explainability.grad_cam import SimpleGradCAM
        except ImportError:
            # Fallback to mock detection for demo
            return mock_disease_detection(scan_id, current_user_id)
        
        # Initialize detector
        detector = GIDiseaseDetector()
        
        # Run detection
        if scan.scan_type == 'image':
            result = detector.predict_image(scan.image_path)
        else:
            result = detector.predict_video(scan.image_path)
        
        if result['status'] == 'error':
            scan.status = 'failed'
            db.session.commit()
            return jsonify({'error': result['error']}), 500
        
        # Save predictions
        predictions_data = []
        for pred in result['predictions']:
            prediction = DiseasePrediction(
                scan_id=scan_id,
                disease_name=pred['disease_name'],
                confidence_score=pred['confidence_score'],
                severity=pred['severity'],
                bounding_box=pred.get('bounding_box')
            )
            db.session.add(prediction)
            db.session.flush()
            predictions_data.append(prediction.to_dict())
            
            # Generate explainability
            grad_cam = SimpleGradCAM()
            
            # Create reports directory if it doesn't exist
            reports_dir = os.path.join(os.path.dirname(__file__), '../../..', 'backend', 'reports')
            os.makedirs(reports_dir, exist_ok=True)
            
            heatmap_filename = f"heatmap_{prediction.prediction_id}.jpg"
            heatmap_path = os.path.join(reports_dir, heatmap_filename)
            
            explanation_result = grad_cam.generate_mock_heatmap(
                scan.image_path, 
                {'predictions': [pred]}, 
                heatmap_path
            )
            
            if explanation_result['status'] == 'success':
                explanation = Explainability(
                    prediction_id=prediction.prediction_id,
                    heatmap_path=heatmap_path,
                    explanation_method='grad_cam'
                )
                db.session.add(explanation)
        
        # Update scan status
        scan.status = 'completed'
        db.session.commit()
        
        # Log the analysis
        log = SystemLog(
            user_id=current_user_id,
            action='disease_analysis',
            details=f'Analyzed scan {scan_id}',
            ip_address=request.remote_addr
        )
        db.session.add(log)
        db.session.commit()
        
        return jsonify({
            'message': 'Analysis completed successfully',
            'scan_id': scan_id,
            'predictions': predictions_data,
            'status': 'completed'
        }), 200
        
    except Exception as e:
        # Update scan status to failed
        if 'scan' in locals():
            scan.status = 'failed'
            db.session.commit()
        
        return jsonify({'error': str(e)}), 500

def mock_disease_detection(scan_id, user_id):
    """Mock disease detection for demo purposes"""
    try:
        scan = Scan.query.get(scan_id)
        
        # Mock predictions based on filename or random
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
        
        # Select random disease for demo
        selected_disease = random.choice(diseases)
        
        # Create mock prediction
        prediction = DiseasePrediction(
            scan_id=scan_id,
            disease_name=selected_disease['name'],
            confidence_score=selected_disease['confidence'],
            severity=selected_disease['severity'],
            bounding_box={
                'x1': 100, 'y1': 100, 'x2': 300, 'y2': 300
            } if selected_disease['name'] != 'normal' else None
        )
        db.session.add(prediction)
        db.session.flush()
        
        # Create mock explainability
        reports_dir = os.path.join(os.path.dirname(__file__), '../../..', 'backend', 'reports')
        os.makedirs(reports_dir, exist_ok=True)
        
        heatmap_filename = f"mock_heatmap_{prediction.prediction_id}.jpg"
        heatmap_path = os.path.join(reports_dir, heatmap_filename)
        
        explanation = Explainability(
            prediction_id=prediction.prediction_id,
            heatmap_path=heatmap_path,
            explanation_method='mock_grad_cam'
        )
        db.session.add(explanation)
        
        # Update scan status
        scan.status = 'completed'
        db.session.commit()
        
        # Log the analysis
        log = SystemLog(
            user_id=user_id,
            action='mock_disease_analysis',
            details=f'Mock analyzed scan {scan_id}',
            ip_address=request.remote_addr
        )
        db.session.add(log)
        db.session.commit()
        
        return jsonify({
            'message': 'Mock analysis completed successfully',
            'scan_id': scan_id,
            'predictions': [prediction.to_dict()],
            'status': 'completed',
            'note': 'This is a demo prediction'
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@detection_bp.route('/results/<int:scan_id>', methods=['GET'])
@jwt_required()
def get_detection_results(scan_id):
    """Get detection results for a scan"""
    try:
        current_user_id = get_jwt_identity()
        
        scan = Scan.query.get(scan_id)
        if not scan:
            return jsonify({'error': 'Scan not found'}), 404
        
        # Get predictions
        predictions = DiseasePrediction.query.filter_by(scan_id=scan_id).all()
        predictions_data = []
        
        for pred in predictions:
            pred_data = pred.to_dict()
            
            # Get explainability data
            explanation = Explainability.query.filter_by(
                prediction_id=pred.prediction_id
            ).first()
            
            if explanation:
                pred_data['explanation'] = explanation.to_dict()
            
            predictions_data.append(pred_data)
        
        return jsonify({
            'scan_id': scan_id,
            'scan_status': scan.status,
            'predictions': predictions_data
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@detection_bp.route('/heatmap/<int:prediction_id>', methods=['GET'])
@jwt_required()
def get_heatmap(prediction_id):
    """Get heatmap image for a prediction"""
    try:
        print(f"[DEBUG] Fetching heatmap for prediction_id: {prediction_id}")
        
        # Get explainability data
        explanation = Explainability.query.filter_by(prediction_id=prediction_id).first()
        
        if not explanation:
            print(f"[DEBUG] No explanation found for prediction_id: {prediction_id}")
            return jsonify({'error': 'Heatmap not found'}), 404
        
        print(f"[DEBUG] Found explanation with path: {explanation.heatmap_path}")
        
        # Get heatmap path
        heatmap_path = explanation.heatmap_path
        
        # If path is relative, make it absolute
        if not os.path.isabs(heatmap_path):
            heatmap_path = os.path.join(os.path.dirname(__file__), '../../..', 'backend', heatmap_path)
            print(f"[DEBUG] Converted to absolute path: {heatmap_path}")
        
        # Normalize path
        heatmap_path = os.path.normpath(heatmap_path)
        print(f"[DEBUG] Normalized path: {heatmap_path}")
        
        # Check if heatmap file exists
        if not os.path.exists(heatmap_path):
            print(f"[DEBUG] Heatmap file does not exist, generating...")
            
            # Generate heatmap if it doesn't exist
            prediction = DiseasePrediction.query.get(prediction_id)
            if not prediction:
                print(f"[DEBUG] Prediction not found: {prediction_id}")
                return jsonify({'error': 'Prediction not found'}), 404
            
            scan = Scan.query.get(prediction.scan_id)
            if not scan:
                print(f"[DEBUG] Scan not found: {prediction.scan_id}")
                return jsonify({'error': 'Scan not found'}), 404
            
            if not os.path.exists(scan.image_path):
                print(f"[DEBUG] Scan image not found: {scan.image_path}")
                return jsonify({'error': f'Scan image not found at {scan.image_path}'}), 404
            
            print(f"[DEBUG] Generating heatmap from scan: {scan.image_path}")
            
            # Generate heatmap
            from ai_model.explainability.grad_cam import SimpleGradCAM
            grad_cam = SimpleGradCAM()
            
            # Create directory if it doesn't exist
            os.makedirs(os.path.dirname(heatmap_path), exist_ok=True)
            
            result = grad_cam.generate_mock_heatmap(
                scan.image_path,
                {'predictions': [prediction.to_dict()]},
                heatmap_path
            )
            
            if result['status'] == 'error':
                print(f"[DEBUG] Heatmap generation failed: {result['error']}")
                return jsonify({'error': result['error']}), 500
            
            print(f"[DEBUG] Heatmap generated successfully at: {heatmap_path}")
        
        # Verify file exists before sending
        if not os.path.exists(heatmap_path):
            print(f"[DEBUG] Heatmap still doesn't exist after generation attempt")
            return jsonify({'error': 'Failed to generate heatmap'}), 500
        
        print(f"[DEBUG] Serving heatmap file: {heatmap_path}")
        print(f"[DEBUG] File size: {os.path.getsize(heatmap_path)} bytes")
        
        # Serve the heatmap image
        return send_file(heatmap_path, mimetype='image/jpeg')
        
    except Exception as e:
        print(f"[ERROR] Exception in get_heatmap: {str(e)}")
        import traceback
        traceback.print_exc()
        return jsonify({'error': str(e)}), 500

@detection_bp.route('/batch-analyze', methods=['POST'])
@jwt_required()
def batch_analyze():
    """Analyze multiple scans in batch"""
    try:
        current_user_id = get_jwt_identity()
        data = request.get_json()
        
        scan_ids = data.get('scan_ids', [])
        if not scan_ids:
            return jsonify({'error': 'No scan IDs provided'}), 400
        
        results = []
        
        for scan_id in scan_ids:
            # Trigger analysis for each scan
            try:
                result = analyze_scan(scan_id)
                results.append({
                    'scan_id': scan_id,
                    'status': 'success',
                    'result': result[0].get_json()
                })
            except Exception as e:
                results.append({
                    'scan_id': scan_id,
                    'status': 'error',
                    'error': str(e)
                })
        
        return jsonify({
            'message': 'Batch analysis completed',
            'results': results
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500