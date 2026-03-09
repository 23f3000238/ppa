import os
import csv
import io
from flask import Blueprint, request, jsonify, current_app, send_file
from flask_jwt_extended import jwt_required, get_jwt, get_jwt_identity
from datetime import datetime
from models import db, User, Student, Company, PlacementDrive, Application
from functools import wraps

student_bp = Blueprint('student', __name__, url_prefix='/api/student')


def student_required(fn):
    @wraps(fn)
    @jwt_required()
    def wrapper(*args, **kwargs):
        claims = get_jwt()
        if claims.get('role') != 'student':
            return jsonify({'message': 'Student access required'}), 403
        return fn(*args, **kwargs)
    return wrapper


def get_current_student():
    user_id = int(get_jwt_identity())
    return Student.query.filter_by(user_id=user_id).first()


@student_bp.route('/profile', methods=['GET'])
@student_required
def get_profile():
    student = get_current_student()
    if not student:
        return jsonify({'message': 'Profile not found'}), 404
    return jsonify({'student': student.to_dict(include_user=True)}), 200


@student_bp.route('/profile', methods=['PUT'])
@student_required
def update_profile():
    student = get_current_student()
    if not student:
        return jsonify({'message': 'Profile not found'}), 404

    data = request.get_json()
    updatable = ['name', 'branch', 'year', 'cgpa', 'phone', 'skills', 'experience', 'bio']
    for field in updatable:
        if field in data:
            setattr(student, field, data[field])
    student.updated_at = datetime.utcnow()
    db.session.commit()
    return jsonify({'message': 'Profile updated', 'student': student.to_dict()}), 200


@student_bp.route('/profile/resume', methods=['POST'])
@student_required
def upload_resume():
    student = get_current_student()
    if 'resume' not in request.files:
        return jsonify({'message': 'No file provided'}), 400

    file = request.files['resume']
    if file.filename == '':
        return jsonify({'message': 'No file selected'}), 400

    if not file.filename.lower().endswith('.pdf'):
        return jsonify({'message': 'Only PDF files allowed'}), 400

    upload_dir = os.path.join(current_app.config['UPLOAD_FOLDER'], 'resumes')
    os.makedirs(upload_dir, exist_ok=True)
    filename = f'student_{student.id}_{int(datetime.utcnow().timestamp())}.pdf'
    filepath = os.path.join(upload_dir, filename)
    file.save(filepath)

    student.resume_path = filepath
    db.session.commit()
    return jsonify({'message': 'Resume uploaded successfully'}), 200


@student_bp.route('/dashboard', methods=['GET'])
@student_required
def dashboard():
    student = get_current_student()
    total_apps = student.applications.count()
    shortlisted = student.applications.filter_by(status='shortlisted').count()
    selected = student.applications.filter_by(status='selected').count()
    rejected = student.applications.filter_by(status='rejected').count()

    # Upcoming deadlines
    now = datetime.utcnow()
    upcoming = PlacementDrive.query.filter(
        PlacementDrive.status == 'approved',
        PlacementDrive.application_deadline > now
    ).order_by(PlacementDrive.application_deadline).limit(5).all()

    return jsonify({
        'student': student.to_dict(),
        'total_applications': total_apps,
        'shortlisted': shortlisted,
        'selected': selected,
        'rejected': rejected,
        'upcoming_deadlines': [d.to_dict(include_company=True) for d in upcoming]
    }), 200


@student_bp.route('/drives', methods=['GET'])
@student_required
def get_available_drives():
    student = get_current_student()
    search = request.args.get('search', '')
    branch_filter = request.args.get('branch', '')
    eligible_only = request.args.get('eligible_only', 'false').lower() == 'true'

    now = datetime.utcnow()
    query = PlacementDrive.query.filter(
        PlacementDrive.status == 'approved',
        PlacementDrive.application_deadline > now
    )

    if search:
        query = query.join(Company).filter(
            db.or_(
                PlacementDrive.title.ilike(f'%{search}%'),
                Company.name.ilike(f'%{search}%'),
                PlacementDrive.skills_required.ilike(f'%{search}%')
            )
        )

    drives = query.order_by(PlacementDrive.application_deadline).all()

    # Get student's applied drive IDs
    applied_ids = {a.drive_id for a in student.applications.all()}

    result = []
    for drive in drives:
        d = drive.to_dict(include_company=True)
        d['already_applied'] = drive.id in applied_ids
        d['is_eligible'] = check_eligibility(student, drive)
        if eligible_only and not d['is_eligible']:
            continue
        result.append(d)

    return jsonify({'drives': result}), 200


def check_eligibility(student, drive):
    if drive.min_cgpa and student.cgpa < drive.min_cgpa:
        return False
    if drive.eligible_branches:
        branches = [b.strip().lower() for b in drive.eligible_branches.split(',')]
        if branches and student.branch and student.branch.lower() not in branches:
            return False
    if drive.eligible_years:
        years = [int(y.strip()) for y in drive.eligible_years.split(',') if y.strip().isdigit()]
        if years and student.year not in years:
            return False
    return True


@student_bp.route('/drives/<int:drive_id>', methods=['GET'])
@student_required
def get_drive_detail(drive_id):
    student = get_current_student()
    drive = PlacementDrive.query.filter_by(id=drive_id, status='approved').first_or_404()
    d = drive.to_dict(include_company=True)
    existing = Application.query.filter_by(student_id=student.id, drive_id=drive_id).first()
    d['already_applied'] = bool(existing)
    d['application'] = existing.to_dict() if existing else None
    d['is_eligible'] = check_eligibility(student, drive)
    return jsonify({'drive': d}), 200


@student_bp.route('/apply/<int:drive_id>', methods=['POST'])
@student_required
def apply_to_drive(drive_id):
    student = get_current_student()
    drive = PlacementDrive.query.filter_by(id=drive_id, status='approved').first_or_404()

    # Check deadline
    if datetime.utcnow() > drive.application_deadline:
        return jsonify({'message': 'Application deadline has passed'}), 400

    # Check duplicate
    existing = Application.query.filter_by(student_id=student.id, drive_id=drive_id).first()
    if existing:
        return jsonify({'message': 'Already applied to this drive'}), 409

    # Check eligibility
    if not check_eligibility(student, drive):
        return jsonify({'message': 'You do not meet the eligibility criteria'}), 400

    app = Application(student_id=student.id, drive_id=drive_id, status='applied')
    db.session.add(app)
    db.session.commit()
    return jsonify({'message': 'Application submitted successfully', 'application': app.to_dict()}), 201


@student_bp.route('/applications', methods=['GET'])
@student_required
def get_applications():
    student = get_current_student()
    apps = student.applications.order_by(Application.applied_at.desc()).all()
    return jsonify({'applications': [a.to_dict(include_drive=True) for a in apps]}), 200


@student_bp.route('/applications/export', methods=['GET'])
@student_required
def export_applications():
    from jobs.tasks import export_applications_task
    student = get_current_student()
    # Trigger async task
    task = export_applications_task.delay(student.id)
    return jsonify({'message': 'Export started. You will receive an email when ready.', 'task_id': task.id}), 202


@student_bp.route('/applications/export/sync', methods=['GET'])
@student_required
def export_applications_sync():
    """Synchronous export for immediate download"""
    student = get_current_student()
    apps = student.applications.order_by(Application.applied_at.desc()).all()

    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(['Application ID', 'Company Name', 'Drive Title', 'Status',
                     'Applied Date', 'Interview Date', 'Offer Salary', 'Feedback'])

    for a in apps:
        writer.writerow([
            a.id,
            a.drive.company.name if a.drive and a.drive.company else '',
            a.drive.title if a.drive else '',
            a.status,
            a.applied_at.strftime('%Y-%m-%d') if a.applied_at else '',
            a.interview_date.strftime('%Y-%m-%d %H:%M') if a.interview_date else '',
            a.offer_salary or '',
            a.feedback or ''
        ])

    output.seek(0)
    return send_file(
        io.BytesIO(output.getvalue().encode()),
        mimetype='text/csv',
        as_attachment=True,
        download_name=f'applications_{student.roll_number}.csv'
    )
