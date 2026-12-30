from flask import Blueprint, request, jsonify, current_app
from flask_jwt_extended import jwt_required, get_jwt_identity
from werkzeug.utils import secure_filename
from app import db
from app.models.user import User
from app.models.patient import Patient
from app.models.scan import Scan
from app.models.system_log import SystemLog
import os
import uuid

upload_bp = Blueprint('upload', __name__)

def allowed_file(filename):
    """Check if file extension is allowed"""
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in current_app.config['ALLOWED_EXTENSIONS']

@upload_bp.route('/file', methods=['POST'])
@jwt_required()
def upload_file():
    """Upload medical image or video file"""
    try:
        current_user_id = get_jwt_identity()
        user = User.query.get(current_user_id)
        
        if not user:
            return jsonify({'error': 'User not found'}), 404
        
        # Check if file is present
        if 'file' not in request.files:
            return jsonify({'error': 'No file provided'}), 400
        
        file = request.files['file']
        if file.filename == '':
            return jsonify({'error': 'No file selected'}), 400
        
        # Validate file
        if not allowed_file(file.filename):
            return jsonify({'error': 'File type not allowed'}), 400
        
        # Get patient info from form data
        patient_name = request.form.get('patient_name', 'Unknown Patient')
        patient_age = request.form.get('patient_age')
        patient_gender = request.form.get('patient_gender')
        
        # Create or get patient
        patient = Patient(
            name=patient_name,
            age=int(patient_age) if patient_age else None,
            gender=patient_gender,
            created_by=current_user_id
        )
        db.session.add(patient)
        db.session.flush()  # Get patient_id
        
        # Generate unique filename
        filename = secure_filename(file.filename)
        unique_filename = f"{uuid.uuid4()}_{filename}"
        
        # Ensure upload directory exists
        upload_dir = current_app.config['UPLOAD_FOLDER']
        os.makedirs(upload_dir, exist_ok=True)
        
        # Save file
        file_path = os.path.join(upload_dir, unique_filename)
        file.save(file_path)
        
        # Determine scan type
        file_ext = filename.rsplit('.', 1)[1].lower()
        scan_type = 'video' if file_ext in ['mp4', 'avi', 'mov'] else 'image'
        
        # Create scan record
        scan = Scan(
            patient_id=patient.patient_id,
            uploaded_by=current_user_id,
            image_path=file_path,
            scan_type=scan_type,
            file_size=os.path.getsize(file_path),
            status='uploaded'
        )
        db.session.add(scan)
        db.session.commit()
        
        # Log the upload
        log = SystemLog(
            user_id=current_user_id,
            action='file_upload',
            details=f'Uploaded {scan_type}: {filename}',
            ip_address=request.remote_addr
        )
        db.session.add(log)
        db.session.commit()
        
        return jsonify({
            'message': 'File uploaded successfully',
            'scan_id': scan.scan_id,
            'patient_id': patient.patient_id,
            'file_path': file_path,
            'scan_type': scan_type
        }), 201
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

@upload_bp.route('/scans', methods=['GET'])
@jwt_required()
def get_scans():
    """Get list of uploaded scans"""
    try:
        current_user_id = get_jwt_identity()
        user = User.query.get(current_user_id)
        
        if not user:
            return jsonify({'error': 'User not found'}), 404
        
        # Get scans based on user role
        if user.role == 'admin':
            scans = Scan.query.order_by(Scan.uploaded_at.desc()).all()
        else:
            scans = Scan.query.filter_by(
                uploaded_by=current_user_id
            ).order_by(Scan.uploaded_at.desc()).all()
        
        scans_data = []
        for scan in scans:
            scan_data = scan.to_dict()
            # Add patient info
            if scan.patient:
                scan_data['patient'] = scan.patient.to_dict()
            # Add uploader info
            if scan.uploader:
                scan_data['uploader_name'] = scan.uploader.name
            scans_data.append(scan_data)
        
        return jsonify({'scans': scans_data}), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@upload_bp.route('/scan/<int:scan_id>', methods=['GET'])
@jwt_required()
def get_scan(scan_id):
    """Get specific scan details"""
    try:
        current_user_id = get_jwt_identity()
        user = User.query.get(current_user_id)
        
        scan = Scan.query.get(scan_id)
        if not scan:
            return jsonify({'error': 'Scan not found'}), 404
        
        # Check permissions
        if user.role != 'admin' and scan.uploaded_by != current_user_id:
            return jsonify({'error': 'Access denied'}), 403
        
        scan_data = scan.to_dict()
        
        # Add patient info
        if scan.patient:
            scan_data['patient'] = scan.patient.to_dict()
        
        # Add predictions
        predictions = [pred.to_dict() for pred in scan.predictions]
        scan_data['predictions'] = predictions
        
        return jsonify({'scan': scan_data}), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500