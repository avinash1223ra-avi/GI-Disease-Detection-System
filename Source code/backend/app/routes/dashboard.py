from flask import Blueprint, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from app import db
from app.models.user import User
from app.models.scan import Scan
from app.models.disease_prediction import DiseasePrediction
from app.models.system_log import SystemLog
from sqlalchemy import func, desc

dashboard_bp = Blueprint('dashboard', __name__)

@dashboard_bp.route('/stats', methods=['GET'])
@jwt_required()
def get_dashboard_stats():
    """Get dashboard statistics"""
    try:
        current_user_id = get_jwt_identity()
        user = User.query.get(current_user_id)
        
        if not user:
            return jsonify({'error': 'User not found'}), 404
        
        # Total scans
        total_scans = Scan.query.count()
        
        # Total predictions
        total_predictions = DiseasePrediction.query.count()
        
        # Disease distribution
        disease_stats = db.session.query(
            DiseasePrediction.disease_name,
            func.count(DiseasePrediction.prediction_id).label('count')
        ).group_by(DiseasePrediction.disease_name).all()
        
        disease_distribution = [
            {'disease': stat.disease_name, 'count': stat.count}
            for stat in disease_stats
        ]
        
        # Recent scans
        recent_scans = Scan.query.order_by(desc(Scan.uploaded_at)).limit(5).all()
        recent_scans_data = []
        
        for scan in recent_scans:
            scan_data = scan.to_dict()
            # Get patient name if exists
            if scan.patient:
                scan_data['patient_name'] = scan.patient.name
            # Get latest prediction
            latest_prediction = DiseasePrediction.query.filter_by(
                scan_id=scan.scan_id
            ).order_by(desc(DiseasePrediction.predicted_at)).first()
            
            if latest_prediction:
                scan_data['latest_prediction'] = latest_prediction.to_dict()
            
            recent_scans_data.append(scan_data)
        
        # System accuracy (mock calculation)
        total_normal = DiseasePrediction.query.filter_by(disease_name='normal').count()
        total_abnormal = total_predictions - total_normal
        accuracy = 0.92 if total_predictions > 0 else 0  # Mock accuracy
        
        return jsonify({
            'total_scans': total_scans,
            'total_predictions': total_predictions,
            'accuracy': accuracy,
            'disease_distribution': disease_distribution,
            'recent_scans': recent_scans_data,
            'user_role': user.role
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@dashboard_bp.route('/recent-activity', methods=['GET'])
@jwt_required()
def get_recent_activity():
    """Get recent system activity"""
    try:
        # Get recent system logs
        recent_logs = SystemLog.query.order_by(
            desc(SystemLog.timestamp)
        ).limit(10).all()
        
        activity_data = []
        for log in recent_logs:
            log_data = log.to_dict()
            # Get user name
            if log.user:
                log_data['user_name'] = log.user.name
            activity_data.append(log_data)
        
        return jsonify({'recent_activity': activity_data}), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500