from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from app import db
from app.models.user import User
from app.models.system_log import SystemLog
from app.models.scan import Scan
from app.models.disease_prediction import DiseasePrediction
from sqlalchemy import func, desc

admin_bp = Blueprint('admin', __name__)

def admin_required(f):
    """Decorator to require admin role"""
    def decorated_function(*args, **kwargs):
        current_user_id = get_jwt_identity()
        user = User.query.get(current_user_id)
        if not user or user.role != 'admin':
            return jsonify({'error': 'Admin access required'}), 403
        return f(*args, **kwargs)
    return decorated_function

@admin_bp.route('/users', methods=['GET'])
@jwt_required()
@admin_required
def get_users():
    """Get all users (admin only)"""
    try:
        users = User.query.all()
        users_data = [user.to_dict() for user in users]
        
        return jsonify({'users': users_data}), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@admin_bp.route('/users', methods=['POST'])
@jwt_required()
@admin_required
def create_user():
    """Create new user (admin only)"""
    try:
        data = request.get_json()
        
        # Validate required fields
        required_fields = ['name', 'email', 'password', 'role']
        for field in required_fields:
            if not data.get(field):
                return jsonify({'error': f'{field} is required'}), 400
        
        # Check if user already exists
        if User.query.filter_by(email=data['email']).first():
            return jsonify({'error': 'User already exists'}), 409
        
        # Create new user
        user = User(
            name=data['name'],
            email=data['email'],
            role=data['role']
        )
        user.set_password(data['password'])
        
        db.session.add(user)
        db.session.commit()
        
        # Log user creation
        current_user_id = get_jwt_identity()
        log = SystemLog(
            user_id=current_user_id,
            action='user_creation',
            details=f'Created user: {user.email}',
            ip_address=request.remote_addr
        )
        db.session.add(log)
        db.session.commit()
        
        return jsonify({
            'message': 'User created successfully',
            'user': user.to_dict()
        }), 201
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

@admin_bp.route('/users/<int:user_id>', methods=['PUT'])
@jwt_required()
@admin_required
def update_user(user_id):
    """Update user (admin only)"""
    try:
        user = User.query.get(user_id)
        if not user:
            return jsonify({'error': 'User not found'}), 404
        
        data = request.get_json()
        
        # Update fields
        if 'name' in data:
            user.name = data['name']
        if 'email' in data:
            # Check if email already exists
            existing_user = User.query.filter_by(email=data['email']).first()
            if existing_user and existing_user.user_id != user_id:
                return jsonify({'error': 'Email already exists'}), 409
            user.email = data['email']
        if 'role' in data:
            user.role = data['role']
        if 'is_active' in data:
            user.is_active = data['is_active']
        if 'password' in data:
            user.set_password(data['password'])
        
        db.session.commit()
        
        # Log user update
        current_user_id = get_jwt_identity()
        log = SystemLog(
            user_id=current_user_id,
            action='user_update',
            details=f'Updated user: {user.email}',
            ip_address=request.remote_addr
        )
        db.session.add(log)
        db.session.commit()
        
        return jsonify({
            'message': 'User updated successfully',
            'user': user.to_dict()
        }), 200
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

@admin_bp.route('/users/<int:user_id>', methods=['DELETE'])
@jwt_required()
@admin_required
def delete_user(user_id):
    """Delete user (admin only)"""
    try:
        current_user_id = get_jwt_identity()
        
        # Prevent self-deletion
        if user_id == current_user_id:
            return jsonify({'error': 'Cannot delete your own account'}), 400
        
        user = User.query.get(user_id)
        if not user:
            return jsonify({'error': 'User not found'}), 404
        
        user_email = user.email
        db.session.delete(user)
        db.session.commit()
        
        # Log user deletion
        log = SystemLog(
            user_id=current_user_id,
            action='user_deletion',
            details=f'Deleted user: {user_email}',
            ip_address=request.remote_addr
        )
        db.session.add(log)
        db.session.commit()
        
        return jsonify({'message': 'User deleted successfully'}), 200
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

@admin_bp.route('/system-stats', methods=['GET'])
@jwt_required()
@admin_required
def get_system_stats():
    """Get comprehensive system statistics"""
    try:
        # User statistics
        total_users = User.query.count()
        active_users = User.query.filter_by(is_active=True).count()
        
        user_roles = db.session.query(
            User.role,
            func.count(User.user_id).label('count')
        ).group_by(User.role).all()
        
        # Scan statistics
        total_scans = Scan.query.count()
        scans_by_type = db.session.query(
            Scan.scan_type,
            func.count(Scan.scan_id).label('count')
        ).group_by(Scan.scan_type).all()
        
        scans_by_status = db.session.query(
            Scan.status,
            func.count(Scan.scan_id).label('count')
        ).group_by(Scan.status).all()
        
        # Disease statistics
        disease_stats = db.session.query(
            DiseasePrediction.disease_name,
            func.count(DiseasePrediction.prediction_id).label('count'),
            func.avg(DiseasePrediction.confidence_score).label('avg_confidence'),
            func.avg(DiseasePrediction.severity).label('avg_severity')
        ).group_by(DiseasePrediction.disease_name).all()
        
        # Recent activity
        recent_logs = SystemLog.query.order_by(
            desc(SystemLog.timestamp)
        ).limit(20).all()
        
        return jsonify({
            'user_stats': {
                'total_users': total_users,
                'active_users': active_users,
                'user_roles': [{'role': r.role, 'count': r.count} for r in user_roles]
            },
            'scan_stats': {
                'total_scans': total_scans,
                'scans_by_type': [{'type': s.scan_type, 'count': s.count} for s in scans_by_type],
                'scans_by_status': [{'status': s.status, 'count': s.count} for s in scans_by_status]
            },
            'disease_stats': [{
                'disease': d.disease_name,
                'count': d.count,
                'avg_confidence': float(d.avg_confidence) if d.avg_confidence else 0,
                'avg_severity': float(d.avg_severity) if d.avg_severity else 0
            } for d in disease_stats],
            'recent_activity': [log.to_dict() for log in recent_logs]
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@admin_bp.route('/system-logs', methods=['GET'])
@jwt_required()
@admin_required
def get_system_logs():
    """Get system logs with pagination"""
    try:
        page = request.args.get('page', 1, type=int)
        per_page = request.args.get('per_page', 50, type=int)
        
        logs = SystemLog.query.order_by(
            desc(SystemLog.timestamp)
        ).paginate(
            page=page,
            per_page=per_page,
            error_out=False
        )
        
        logs_data = []
        for log in logs.items:
            log_data = log.to_dict()
            if log.user:
                log_data['user_name'] = log.user.name
            logs_data.append(log_data)
        
        return jsonify({
            'logs': logs_data,
            'pagination': {
                'page': logs.page,
                'pages': logs.pages,
                'per_page': logs.per_page,
                'total': logs.total,
                'has_next': logs.has_next,
                'has_prev': logs.has_prev
            }
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@admin_bp.route('/performance-metrics', methods=['GET'])
@jwt_required()
@admin_required
def get_performance_metrics():
    """Get system performance metrics"""
    try:
        # Calculate system accuracy (mock calculation)
        total_predictions = DiseasePrediction.query.count()
        high_confidence_predictions = DiseasePrediction.query.filter(
            DiseasePrediction.confidence_score >= 0.8
        ).count()
        
        accuracy = (high_confidence_predictions / total_predictions * 100) if total_predictions > 0 else 0
        
        # Processing time metrics (mock data)
        avg_processing_time = 2.3  # seconds
        
        # System uptime (mock data)
        uptime = "99.8%"
        
        return jsonify({
            'accuracy': round(accuracy, 2),
            'total_predictions': total_predictions,
            'high_confidence_predictions': high_confidence_predictions,
            'avg_processing_time': avg_processing_time,
            'system_uptime': uptime
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500