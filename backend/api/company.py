from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt, get_jwt_identity
from datetime import datetime
from models import db, User, Student, Company, PlacementDrive, Application
from functools import wraps

company_bp = Blueprint('company', __name__, url_prefix='/api/company')


def company_required(fn):
    @wraps(fn)
    @jwt_required()
    def wrapper(*args, **kwargs):
        claims = get_jwt()
        if claims.get('role') != 'company':
            return jsonify({'message': 'Company access required'}), 403
        user_id = int(get_jwt_identity())
        company = Company.query.filter_by(user_id=user_id).first()
        if not company or company.approval_status != 'approved':
            return jsonify({'message': 'Company not approved'}), 403
        return fn(*args, **kwargs)
    return wrapper


def get_current_company():
    user_id = int(get_jwt_identity())
    return Company.query.filter_by(user_id=user_id).first()


@company_bp.route('/profile', methods=['GET'])
@jwt_required()
def get_profile():
    claims = get_jwt()
    if claims.get('role') != 'company':
        return jsonify({'message': 'Company access required'}), 403
    company = get_current_company()
    if not company:
        return jsonify({'message': 'Profile not found'}), 404
    return jsonify({'company': company.to_dict(include_user=True)}), 200


@company_bp.route('/profile', methods=['PUT'])
@jwt_required()
def update_profile():
    claims = get_jwt()
    if claims.get('role') != 'company':
        return jsonify({'message': 'Company access required'}), 403
    company = get_current_company()
    if not company:
        return jsonify({'message': 'Profile not found'}), 404

    data = request.get_json()
    updatable = ['name', 'industry', 'location', 'website', 'hr_name', 'hr_contact', 'description']
    for field in updatable:
        if field in data:
            setattr(company, field, data[field])
    company.updated_at = datetime.utcnow()
    db.session.commit()
    return jsonify({'message': 'Profile updated', 'company': company.to_dict()}), 200


@company_bp.route('/dashboard', methods=['GET'])
@company_required
def dashboard():
    company = get_current_company()
    drives = PlacementDrive.query.filter_by(company_id=company.id).all()
    total_apps = sum(d.applications.count() for d in drives)
    shortlisted = Application.query.join(PlacementDrive).filter(
        PlacementDrive.company_id == company.id,
        Application.status == 'shortlisted'
    ).count()
    selected = Application.query.join(PlacementDrive).filter(
        PlacementDrive.company_id == company.id,
        Application.status == 'selected'
    ).count()

    return jsonify({
        'company': company.to_dict(),
        'total_drives': len(drives),
        'total_applications': total_apps,
        'shortlisted': shortlisted,
        'selected': selected,
        'recent_drives': [d.to_dict() for d in drives[-5:]]
    }), 200


@company_bp.route('/drives', methods=['GET'])
@company_required
def get_drives():
    company = get_current_company()
    drives = PlacementDrive.query.filter_by(company_id=company.id).order_by(PlacementDrive.created_at.desc()).all()
    return jsonify({'drives': [d.to_dict() for d in drives]}), 200


@company_bp.route('/drives', methods=['POST'])
@company_required
def create_drive():
    company = get_current_company()
    data = request.get_json()

    required = ['title', 'application_deadline']
    for f in required:
        if not data.get(f):
            return jsonify({'message': f'{f} is required'}), 400

    try:
        deadline = datetime.fromisoformat(data['application_deadline'])
    except ValueError:
        return jsonify({'message': 'Invalid deadline format'}), 400

    drive_date = None
    if data.get('drive_date'):
        try:
            drive_date = datetime.fromisoformat(data['drive_date'])
        except ValueError:
            pass

    drive = PlacementDrive(
        company_id=company.id,
        title=data['title'].strip(),
        description=data.get('description', ''),
        job_type=data.get('job_type', 'Full-time'),
        location=data.get('location', ''),
        salary_min=data.get('salary_min'),
        salary_max=data.get('salary_max'),
        skills_required=data.get('skills_required', ''),
        min_cgpa=float(data.get('min_cgpa', 0.0)),
        eligible_branches=data.get('eligible_branches', ''),
        eligible_years=data.get('eligible_years', ''),
        application_deadline=deadline,
        drive_date=drive_date,
        status='pending'
    )
    db.session.add(drive)
    db.session.commit()
    return jsonify({'message': 'Drive created. Awaiting admin approval.', 'drive': drive.to_dict()}), 201


@company_bp.route('/drives/<int:drive_id>', methods=['PUT'])
@company_required
def update_drive(drive_id):
    company = get_current_company()
    drive = PlacementDrive.query.filter_by(id=drive_id, company_id=company.id).first_or_404()

    data = request.get_json()
    updatable = ['title', 'description', 'job_type', 'location', 'salary_min', 'salary_max',
                 'skills_required', 'min_cgpa', 'eligible_branches', 'eligible_years']
    for field in updatable:
        if field in data:
            setattr(drive, field, data[field])

    if data.get('application_deadline'):
        drive.application_deadline = datetime.fromisoformat(data['application_deadline'])
    if data.get('drive_date'):
        drive.drive_date = datetime.fromisoformat(data['drive_date'])

    drive.updated_at = datetime.utcnow()
    db.session.commit()
    return jsonify({'message': 'Drive updated', 'drive': drive.to_dict()}), 200


@company_bp.route('/drives/<int:drive_id>/close', methods=['PUT'])
@company_required
def close_drive(drive_id):
    company = get_current_company()
    drive = PlacementDrive.query.filter_by(id=drive_id, company_id=company.id).first_or_404()
    drive.status = 'closed'
    db.session.commit()
    return jsonify({'message': 'Drive closed'}), 200


@company_bp.route('/drives/<int:drive_id>/applications', methods=['GET'])
@company_required
def get_drive_applications(drive_id):
    company = get_current_company()
    drive = PlacementDrive.query.filter_by(id=drive_id, company_id=company.id).first_or_404()
    status_filter = request.args.get('status', '')

    query = Application.query.filter_by(drive_id=drive.id)
    if status_filter:
        query = query.filter_by(status=status_filter)

    apps = query.all()
    return jsonify({'applications': [a.to_dict(include_student=True) for a in apps]}), 200


@company_bp.route('/applications/<int:app_id>/status', methods=['PUT'])
@company_required
def update_application_status(app_id):
    company = get_current_company()
    app = Application.query.get_or_404(app_id)

    # Verify this application belongs to company's drive
    drive = PlacementDrive.query.filter_by(id=app.drive_id, company_id=company.id).first()
    if not drive:
        return jsonify({'message': 'Unauthorized'}), 403

    data = request.get_json()
    valid_statuses = ['applied', 'shortlisted', 'interview_scheduled', 'selected', 'rejected']
    new_status = data.get('status')
    if new_status not in valid_statuses:
        return jsonify({'message': 'Invalid status'}), 400

    app.status = new_status
    if data.get('feedback'):
        app.feedback = data['feedback']
    if data.get('offer_salary'):
        app.offer_salary = float(data['offer_salary'])
    if data.get('interview_date'):
        app.interview_date = datetime.fromisoformat(data['interview_date'])
    if data.get('interview_venue'):
        app.interview_venue = data['interview_venue']
    app.updated_at = datetime.utcnow()
    db.session.commit()

    return jsonify({'message': 'Application status updated', 'application': app.to_dict()}), 200
