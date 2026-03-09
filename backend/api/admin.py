from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt
from datetime import datetime
from models import db, User, Student, Company, PlacementDrive, Application
from functools import wraps

admin_bp = Blueprint('admin', __name__, url_prefix='/api/admin')


def admin_required(fn):
    @wraps(fn)
    @jwt_required()
    def wrapper(*args, **kwargs):
        claims = get_jwt()
        if claims.get('role') != 'admin':
            return jsonify({'message': 'Admin access required'}), 403
        return fn(*args, **kwargs)
    return wrapper


@admin_bp.route('/dashboard', methods=['GET'])
@admin_required
def dashboard():
    total_students = Student.query.count()
    total_companies = Company.query.count()
    approved_companies = Company.query.filter_by(approval_status='approved').count()
    pending_companies = Company.query.filter_by(approval_status='pending').count()
    total_drives = PlacementDrive.query.count()
    approved_drives = PlacementDrive.query.filter_by(status='approved').count()
    pending_drives = PlacementDrive.query.filter_by(status='pending').count()
    total_applications = Application.query.count()
    selected_count = Application.query.filter_by(status='selected').count()

    return jsonify({
        'total_students': total_students,
        'total_companies': total_companies,
        'approved_companies': approved_companies,
        'pending_companies': pending_companies,
        'total_drives': total_drives,
        'approved_drives': approved_drives,
        'pending_drives': pending_drives,
        'total_applications': total_applications,
        'selected_count': selected_count
    }), 200


# ---- Companies ----
@admin_bp.route('/companies', methods=['GET'])
@admin_required
def get_companies():
    search = request.args.get('search', '')
    status = request.args.get('status', '')
    page = int(request.args.get('page', 1))
    per_page = int(request.args.get('per_page', 20))

    query = Company.query
    if search:
        query = query.filter(
            db.or_(Company.name.ilike(f'%{search}%'), Company.industry.ilike(f'%{search}%'))
        )
    if status:
        query = query.filter_by(approval_status=status)

    total = query.count()
    companies = query.offset((page - 1) * per_page).limit(per_page).all()
    return jsonify({
        'companies': [c.to_dict(include_user=True) for c in companies],
        'total': total, 'page': page, 'per_page': per_page
    }), 200


@admin_bp.route('/companies/<int:company_id>/approve', methods=['PUT'])
@admin_required
def approve_company(company_id):
    company = Company.query.get_or_404(company_id)
    company.approval_status = 'approved'
    company.approved_at = datetime.utcnow()
    db.session.commit()
    return jsonify({'message': 'Company approved', 'company': company.to_dict()}), 200


@admin_bp.route('/companies/<int:company_id>/reject', methods=['PUT'])
@admin_required
def reject_company(company_id):
    company = Company.query.get_or_404(company_id)
    company.approval_status = 'rejected'
    db.session.commit()
    return jsonify({'message': 'Company rejected'}), 200


@admin_bp.route('/companies/<int:company_id>/blacklist', methods=['PUT'])
@admin_required
def blacklist_company(company_id):
    company = Company.query.get_or_404(company_id)
    user = User.query.get(company.user_id)
    user.is_blacklisted = not user.is_blacklisted
    db.session.commit()
    status = 'blacklisted' if user.is_blacklisted else 'unblacklisted'
    return jsonify({'message': f'Company {status}'}), 200


@admin_bp.route('/companies/<int:company_id>/deactivate', methods=['PUT'])
@admin_required
def deactivate_company(company_id):
    company = Company.query.get_or_404(company_id)
    user = User.query.get(company.user_id)
    user.is_active = not user.is_active
    db.session.commit()
    status = 'deactivated' if not user.is_active else 'activated'
    return jsonify({'message': f'Company {status}'}), 200


# ---- Students ----
@admin_bp.route('/students', methods=['GET'])
@admin_required
def get_students():
    search = request.args.get('search', '')
    page = int(request.args.get('page', 1))
    per_page = int(request.args.get('per_page', 20))

    query = Student.query
    if search:
        query = query.filter(
            db.or_(
                Student.name.ilike(f'%{search}%'),
                Student.roll_number.ilike(f'%{search}%'),
                Student.branch.ilike(f'%{search}%')
            )
        )

    total = query.count()
    students = query.offset((page - 1) * per_page).limit(per_page).all()
    return jsonify({
        'students': [s.to_dict(include_user=True) for s in students],
        'total': total, 'page': page, 'per_page': per_page
    }), 200


@admin_bp.route('/students/<int:student_id>/blacklist', methods=['PUT'])
@admin_required
def blacklist_student(student_id):
    student = Student.query.get_or_404(student_id)
    user = User.query.get(student.user_id)
    user.is_blacklisted = not user.is_blacklisted
    db.session.commit()
    status = 'blacklisted' if user.is_blacklisted else 'unblacklisted'
    return jsonify({'message': f'Student {status}'}), 200


@admin_bp.route('/students/<int:student_id>/deactivate', methods=['PUT'])
@admin_required
def deactivate_student(student_id):
    student = Student.query.get_or_404(student_id)
    user = User.query.get(student.user_id)
    user.is_active = not user.is_active
    db.session.commit()
    status = 'deactivated' if not user.is_active else 'activated'
    return jsonify({'message': f'Student {status}'}), 200


# ---- Placement Drives ----
@admin_bp.route('/drives', methods=['GET'])
@admin_required
def get_drives():
    status = request.args.get('status', '')
    page = int(request.args.get('page', 1))
    per_page = int(request.args.get('per_page', 20))

    query = PlacementDrive.query
    if status:
        query = query.filter_by(status=status)

    total = query.count()
    drives = query.order_by(PlacementDrive.created_at.desc()).offset((page - 1) * per_page).limit(per_page).all()
    return jsonify({
        'drives': [d.to_dict(include_company=True) for d in drives],
        'total': total, 'page': page, 'per_page': per_page
    }), 200


@admin_bp.route('/drives/<int:drive_id>/approve', methods=['PUT'])
@admin_required
def approve_drive(drive_id):
    drive = PlacementDrive.query.get_or_404(drive_id)
    drive.status = 'approved'
    drive.approved_at = datetime.utcnow()
    db.session.commit()
    return jsonify({'message': 'Drive approved', 'drive': drive.to_dict()}), 200


@admin_bp.route('/drives/<int:drive_id>/reject', methods=['PUT'])
@admin_required
def reject_drive(drive_id):
    drive = PlacementDrive.query.get_or_404(drive_id)
    drive.status = 'rejected'
    db.session.commit()
    return jsonify({'message': 'Drive rejected'}), 200


@admin_bp.route('/drives/<int:drive_id>/close', methods=['PUT'])
@admin_required
def close_drive(drive_id):
    drive = PlacementDrive.query.get_or_404(drive_id)
    drive.status = 'closed'
    db.session.commit()
    return jsonify({'message': 'Drive closed'}), 200


# ---- All Applications ----
@admin_bp.route('/applications', methods=['GET'])
@admin_required
def get_all_applications():
    page = int(request.args.get('page', 1))
    per_page = int(request.args.get('per_page', 20))
    status = request.args.get('status', '')

    query = Application.query
    if status:
        query = query.filter_by(status=status)

    total = query.count()
    apps = query.order_by(Application.applied_at.desc()).offset((page - 1) * per_page).limit(per_page).all()
    return jsonify({
        'applications': [a.to_dict(include_student=True, include_drive=True) for a in apps],
        'total': total, 'page': page, 'per_page': per_page
    }), 200


# ---- Reports ----
@admin_bp.route('/reports/monthly', methods=['GET'])
@admin_required
def monthly_report():
    from sqlalchemy import extract
    year = int(request.args.get('year', datetime.utcnow().year))
    month = int(request.args.get('month', datetime.utcnow().month))

    drives = PlacementDrive.query.filter(
        extract('year', PlacementDrive.created_at) == year,
        extract('month', PlacementDrive.created_at) == month
    ).all()

    apps = Application.query.filter(
        extract('year', Application.applied_at) == year,
        extract('month', Application.applied_at) == month
    ).all()

    selected = [a for a in apps if a.status == 'selected']

    return jsonify({
        'year': year,
        'month': month,
        'drives_count': len(drives),
        'applications_count': len(apps),
        'selected_count': len(selected),
        'drives': [d.to_dict(include_company=True) for d in drives]
    }), 200
