from flask import Blueprint, request, jsonify
from flask_jwt_extended import create_access_token, jwt_required, get_jwt_identity, get_jwt
from datetime import datetime
from models import db, User, Student, Company

auth_bp = Blueprint('auth', __name__, url_prefix='/api/auth')


@auth_bp.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    email = data.get('email', '').strip().lower()
    password = data.get('password', '')

    if not email or not password:
        return jsonify({'message': 'Email and password required'}), 400

    user = User.query.filter_by(email=email).first()
    if not user or not user.check_password(password):
        return jsonify({'message': 'Invalid credentials'}), 401

    if user.is_blacklisted:
        return jsonify({'message': 'Your account has been blacklisted. Contact admin.'}), 403

    if not user.is_active:
        return jsonify({'message': 'Your account is deactivated. Contact admin.'}), 403

    # Additional check for companies: must be approved
    if user.role == 'company':
        company = Company.query.filter_by(user_id=user.id).first()
        if company and company.approval_status == 'pending':
            return jsonify({'message': 'Your company registration is pending admin approval.'}), 403
        if company and company.approval_status == 'rejected':
            return jsonify({'message': 'Your company registration was rejected.'}), 403

    additional_claims = {'role': user.role}
    token = create_access_token(identity=str(user.id), additional_claims=additional_claims)

    profile = None
    if user.role == 'student':
        student = Student.query.filter_by(user_id=user.id).first()
        profile = student.to_dict() if student else None
    elif user.role == 'company':
        company = Company.query.filter_by(user_id=user.id).first()
        profile = company.to_dict() if company else None

    return jsonify({
        'token': token,
        'user': user.to_dict(),
        'profile': profile
    }), 200


@auth_bp.route('/register/student', methods=['POST'])
def register_student():
    data = request.get_json()
    required = ['email', 'password', 'name', 'roll_number']
    for f in required:
        if not data.get(f):
            return jsonify({'message': f'{f} is required'}), 400

    email = data['email'].strip().lower()
    if User.query.filter_by(email=email).first():
        return jsonify({'message': 'Email already registered'}), 409

    if Student.query.filter_by(roll_number=data['roll_number']).first():
        return jsonify({'message': 'Roll number already registered'}), 409

    user = User(email=email, role='student')
    user.set_password(data['password'])
    db.session.add(user)
    db.session.flush()

    student = Student(
        user_id=user.id,
        name=data['name'].strip(),
        roll_number=data['roll_number'].strip(),
        branch=data.get('branch', ''),
        year=data.get('year', 1),
        cgpa=float(data.get('cgpa', 0.0)),
        phone=data.get('phone', '')
    )
    db.session.add(student)
    db.session.commit()

    return jsonify({'message': 'Student registered successfully'}), 201


@auth_bp.route('/register/company', methods=['POST'])
def register_company():
    data = request.get_json()
    required = ['email', 'password', 'name']
    for f in required:
        if not data.get(f):
            return jsonify({'message': f'{f} is required'}), 400

    email = data['email'].strip().lower()
    if User.query.filter_by(email=email).first():
        return jsonify({'message': 'Email already registered'}), 409

    user = User(email=email, role='company')
    user.set_password(data['password'])
    db.session.add(user)
    db.session.flush()

    company = Company(
        user_id=user.id,
        name=data['name'].strip(),
        industry=data.get('industry', ''),
        location=data.get('location', ''),
        website=data.get('website', ''),
        hr_name=data.get('hr_name', ''),
        hr_contact=data.get('hr_contact', ''),
        description=data.get('description', ''),
        approval_status='pending'
    )
    db.session.add(company)
    db.session.commit()

    return jsonify({'message': 'Company registered successfully. Awaiting admin approval.'}), 201


@auth_bp.route('/me', methods=['GET'])
@jwt_required()
def me():
    user_id = int(get_jwt_identity())
    user = User.query.get_or_404(user_id)

    profile = None
    if user.role == 'student':
        student = Student.query.filter_by(user_id=user.id).first()
        profile = student.to_dict() if student else None
    elif user.role == 'company':
        company = Company.query.filter_by(user_id=user.id).first()
        profile = company.to_dict() if company else None

    return jsonify({'user': user.to_dict(), 'profile': profile}), 200
