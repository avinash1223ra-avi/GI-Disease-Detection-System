from flask import Blueprint, jsonify, send_file
from flask_jwt_extended import jwt_required, get_jwt_identity
from app import db
from app.models.scan import Scan
from app.models.disease_prediction import DiseasePrediction
from app.models.report import Report
from app.models.system_log import SystemLog
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
import os
from datetime import datetime

reports_bp = Blueprint('reports', __name__)

@reports_bp.route('/generate/<int:scan_id>', methods=['POST'])
@jwt_required()
def generate_report(scan_id):
    """Generate PDF report for scan results"""
    try:
        current_user_id = get_jwt_identity()
        
        # Get scan and predictions
        scan = Scan.query.get(scan_id)
        if not scan:
            return jsonify({'error': 'Scan not found'}), 404
        
        predictions = DiseasePrediction.query.filter_by(scan_id=scan_id).all()
        
        # Create reports directory
        reports_dir = 'reports'
        os.makedirs(reports_dir, exist_ok=True)
        
        # Generate report filename
        report_filename = f"gi_report_{scan_id}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf"
        report_path = os.path.join(reports_dir, report_filename)
        
        # Create PDF report
        create_pdf_report(scan, predictions, report_path)
        
        # Save report record
        report = Report(
            scan_id=scan_id,
            report_path=report_path,
            generated_by=current_user_id,
            report_type='pdf'
        )
        db.session.add(report)
        db.session.commit()
        
        # Log report generation
        log = SystemLog(
            user_id=current_user_id,
            action='report_generation',
            details=f'Generated report for scan {scan_id}',
            ip_address='127.0.0.1'
        )
        db.session.add(log)
        db.session.commit()
        
        return jsonify({
            'message': 'Report generated successfully',
            'report_id': report.report_id,
            'report_path': report_path
        }), 201
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

def create_pdf_report(scan, predictions, report_path):
    """Create PDF report with scan results"""
    doc = SimpleDocTemplate(report_path, pagesize=letter)
    styles = getSampleStyleSheet()
    story = []
    
    # Title
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=24,
        spaceAfter=30,
        textColor=colors.darkblue,
        alignment=1  # Center alignment
    )
    
    story.append(Paragraph("GI Disease Detection Report", title_style))
    story.append(Spacer(1, 20))
    
    # Patient Information
    story.append(Paragraph("Patient Information", styles['Heading2']))
    
    patient_data = [
        ['Patient Name:', scan.patient.name if scan.patient else 'Unknown'],
        ['Patient Age:', str(scan.patient.age) if scan.patient and scan.patient.age else 'N/A'],
        ['Gender:', scan.patient.gender if scan.patient else 'N/A'],
        ['Scan Date:', scan.uploaded_at.strftime('%Y-%m-%d %H:%M:%S')],
        ['Scan Type:', scan.scan_type.title()],
        ['Scan ID:', str(scan.scan_id)]
    ]
    
    patient_table = Table(patient_data, colWidths=[2*inch, 3*inch])
    patient_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (0, -1), colors.lightgrey),
        ('TEXTCOLOR', (0, 0), (-1, -1), colors.black),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('FONTNAME', (0, 0), (-1, -1), 'Helvetica'),
        ('FONTSIZE', (0, 0), (-1, -1), 10),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 12),
        ('BACKGROUND', (1, 0), (1, -1), colors.beige),
        ('GRID', (0, 0), (-1, -1), 1, colors.black)
    ]))
    
    story.append(patient_table)
    story.append(Spacer(1, 20))
    
    # Detection Results
    story.append(Paragraph("Detection Results", styles['Heading2']))
    
    if predictions:
        for i, pred in enumerate(predictions, 1):
            story.append(Paragraph(f"Finding #{i}", styles['Heading3']))
            
            # Determine severity level
            severity_level = "Low"
            if pred.severity > 7:
                severity_level = "High"
            elif pred.severity > 4:
                severity_level = "Medium"
            
            # Color code based on disease
            if pred.disease_name == 'normal':
                result_color = colors.green
            elif pred.severity > 6:
                result_color = colors.red
            else:
                result_color = colors.orange
            
            result_data = [
                ['Disease:', pred.disease_name.replace('_', ' ').title()],
                ['Confidence:', f"{pred.confidence_score:.2%}"],
                ['Severity Score:', f"{pred.severity:.1f}/10"],
                ['Severity Level:', severity_level],
                ['Detection Time:', pred.predicted_at.strftime('%Y-%m-%d %H:%M:%S')]
            ]
            
            result_table = Table(result_data, colWidths=[2*inch, 3*inch])
            result_table.setStyle(TableStyle([
                ('BACKGROUND', (0, 0), (0, -1), colors.lightgrey),
                ('TEXTCOLOR', (0, 0), (-1, -1), colors.black),
                ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
                ('FONTNAME', (0, 0), (-1, -1), 'Helvetica'),
                ('FONTSIZE', (0, 0), (-1, -1), 10),
                ('BOTTOMPADDING', (0, 0), (-1, -1), 12),
                ('BACKGROUND', (1, 0), (1, -1), colors.beige),
                ('GRID', (0, 0), (-1, -1), 1, colors.black),
                ('TEXTCOLOR', (1, 0), (1, 0), result_color),  # Disease name color
                ('FONTNAME', (1, 0), (1, 0), 'Helvetica-Bold')
            ]))
            
            story.append(result_table)
            story.append(Spacer(1, 15))
    else:
        story.append(Paragraph("No predictions available for this scan.", styles['Normal']))
    
    # Summary and Recommendations
    story.append(Spacer(1, 20))
    story.append(Paragraph("Summary & Recommendations", styles['Heading2']))
    
    if predictions:
        # Find highest severity prediction
        max_severity_pred = max(predictions, key=lambda x: x.severity)
        
        if max_severity_pred.disease_name == 'normal':
            summary_text = "The analysis indicates normal tissue with no significant abnormalities detected."
            recommendation = "Continue regular screening as recommended by your healthcare provider."
        else:
            summary_text = f"The analysis detected {max_severity_pred.disease_name.replace('_', ' ')} with {max_severity_pred.confidence_score:.1%} confidence."
            
            if max_severity_pred.severity > 7:
                recommendation = "High severity detected. Immediate consultation with a gastroenterologist is recommended."
            elif max_severity_pred.severity > 4:
                recommendation = "Moderate findings detected. Follow-up with your healthcare provider is advised."
            else:
                recommendation = "Mild findings detected. Monitor symptoms and discuss with your healthcare provider."
    else:
        summary_text = "Analysis could not be completed."
        recommendation = "Please consult with your healthcare provider for further evaluation."
    
    story.append(Paragraph(summary_text, styles['Normal']))
    story.append(Spacer(1, 10))
    story.append(Paragraph(f"<b>Recommendation:</b> {recommendation}", styles['Normal']))
    
    # Disclaimer
    story.append(Spacer(1, 30))
    disclaimer_style = ParagraphStyle(
        'Disclaimer',
        parent=styles['Normal'],
        fontSize=8,
        textColor=colors.grey,
        alignment=1
    )
    
    disclaimer_text = """
    <b>DISCLAIMER:</b> This report is generated by an AI-powered diagnostic system for educational and research purposes. 
    The results should not be used as the sole basis for medical diagnosis or treatment decisions. 
    Always consult with qualified healthcare professionals for proper medical evaluation and treatment.
    """
    
    story.append(Paragraph(disclaimer_text, disclaimer_style))
    
    # Build PDF
    doc.build(story)

@reports_bp.route('/download/<int:report_id>', methods=['GET'])
@jwt_required()
def download_report(report_id):
    """Download generated report"""
    try:
        current_user_id = get_jwt_identity()
        
        report = Report.query.get(report_id)
        if not report:
            return jsonify({'error': 'Report not found'}), 404
        
        # Check if file exists
        if not os.path.exists(report.report_path):
            return jsonify({'error': 'Report file not found'}), 404
        
        return send_file(
            report.report_path,
            as_attachment=True,
            download_name=f"gi_report_{report.scan_id}.pdf"
        )
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@reports_bp.route('/list', methods=['GET'])
@jwt_required()
def list_reports():
    """List all generated reports"""
    try:
        current_user_id = get_jwt_identity()
        
        reports = Report.query.order_by(Report.generated_at.desc()).all()
        reports_data = []
        
        for report in reports:
            report_data = report.to_dict()
            
            # Add scan info
            if report.scan:
                report_data['scan'] = report.scan.to_dict()
                if report.scan.patient:
                    report_data['patient_name'] = report.scan.patient.name
            
            # Add generator info
            if report.generator:
                report_data['generated_by_name'] = report.generator.name
            
            reports_data.append(report_data)
        
        return jsonify({'reports': reports_data}), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500