from datetime import datetime
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash

db = SQLAlchemy()


class User(db.Model):
    __tablename__ = 'users'
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(120), unique=True, nullable=False, index=True)
    password_hash = db.Column(db.String(256), nullable=False)
    role = db.Column(db.String(20), nullable=False)  # admin / company / student
    is_active = db.Column(db.Boolean, default=True)
    is_blacklisted = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    student = db.relationship('Student', backref='user', uselist=False, cascade='all, delete-orphan')
    company = db.relationship('Company', backref='user', uselist=False, cascade='all, delete-orphan')

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

    def to_dict(self):
        return {
            'id': self.id,
            'email': self.email,
            'role': self.role,
            'is_active': self.is_active,
            'is_blacklisted': self.is_blacklisted,
            'created_at': self.created_at.isoformat()
        }


class Student(db.Model):
    __tablename__ = 'students'
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), unique=True, nullable=False)
    name = db.Column(db.String(100), nullable=False)
    roll_number = db.Column(db.String(50), unique=True, nullable=False)
    branch = db.Column(db.String(100))
    year = db.Column(db.Integer)
    cgpa = db.Column(db.Float, default=0.0)
    phone = db.Column(db.String(15))
    skills = db.Column(db.Text)           # comma-separated
    resume_path = db.Column(db.String(255))
    experience = db.Column(db.Text)
    bio = db.Column(db.Text)
    photo_path = db.Column(db.String(255))
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    applications = db.relationship('Application', backref='student', lazy='dynamic', cascade='all, delete-orphan')

    def to_dict(self, include_user=False):
        data = {
            'id': self.id,
            'user_id': self.user_id,
            'name': self.name,
            'roll_number': self.roll_number,
            'branch': self.branch,
            'year': self.year,
            'cgpa': self.cgpa,
            'phone': self.phone,
            'skills': self.skills,
            'experience': self.experience,
            'bio': self.bio,
            'has_resume': bool(self.resume_path),
            'updated_at': self.updated_at.isoformat() if self.updated_at else None
        }
        if include_user and self.user:
            data['email'] = self.user.email
            data['is_active'] = self.user.is_active
            data['is_blacklisted'] = self.user.is_blacklisted
        return data


class Company(db.Model):
    __tablename__ = 'companies'
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), unique=True, nullable=False)
    name = db.Column(db.String(150), nullable=False)
    industry = db.Column(db.String(100))
    location = db.Column(db.String(200))
    website = db.Column(db.String(200))
    hr_name = db.Column(db.String(100))
    hr_contact = db.Column(db.String(15))
    description = db.Column(db.Text)
    logo_path = db.Column(db.String(255))
    approval_status = db.Column(db.String(20), default='pending')  # pending / approved / rejected
    approved_at = db.Column(db.DateTime)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    drives = db.relationship('PlacementDrive', backref='company', lazy='dynamic', cascade='all, delete-orphan')

    def to_dict(self, include_user=False):
        data = {
            'id': self.id,
            'user_id': self.user_id,
            'name': self.name,
            'industry': self.industry,
            'location': self.location,
            'website': self.website,
            'hr_name': self.hr_name,
            'hr_contact': self.hr_contact,
            'description': self.description,
            'approval_status': self.approval_status,
            'approved_at': self.approved_at.isoformat() if self.approved_at else None,
            'updated_at': self.updated_at.isoformat() if self.updated_at else None
        }
        if include_user and self.user:
            data['email'] = self.user.email
            data['is_active'] = self.user.is_active
            data['is_blacklisted'] = self.user.is_blacklisted
        return data


class PlacementDrive(db.Model):
    __tablename__ = 'placement_drives'
    id = db.Column(db.Integer, primary_key=True)
    company_id = db.Column(db.Integer, db.ForeignKey('companies.id'), nullable=False)
    title = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text)
    job_type = db.Column(db.String(50))   # Full-time / Internship / Contract
    location = db.Column(db.String(200))
    salary_min = db.Column(db.Float)
    salary_max = db.Column(db.Float)
    skills_required = db.Column(db.Text)
    min_cgpa = db.Column(db.Float, default=0.0)
    eligible_branches = db.Column(db.Text)   # comma-separated
    eligible_years = db.Column(db.Text)      # comma-separated
    application_deadline = db.Column(db.DateTime, nullable=False)
    drive_date = db.Column(db.DateTime)
    status = db.Column(db.String(20), default='pending')  # pending / approved / closed / rejected
    approved_at = db.Column(db.DateTime)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    applications = db.relationship('Application', backref='drive', lazy='dynamic', cascade='all, delete-orphan')

    def to_dict(self, include_company=False):
        data = {
            'id': self.id,
            'company_id': self.company_id,
            'title': self.title,
            'description': self.description,
            'job_type': self.job_type,
            'location': self.location,
            'salary_min': self.salary_min,
            'salary_max': self.salary_max,
            'skills_required': self.skills_required,
            'min_cgpa': self.min_cgpa,
            'eligible_branches': self.eligible_branches,
            'eligible_years': self.eligible_years,
            'application_deadline': self.application_deadline.isoformat() if self.application_deadline else None,
            'drive_date': self.drive_date.isoformat() if self.drive_date else None,
            'status': self.status,
            'approved_at': self.approved_at.isoformat() if self.approved_at else None,
            'created_at': self.created_at.isoformat(),
            'application_count': self.applications.count()
        }
        if include_company and self.company:
            data['company_name'] = self.company.name
            data['company_industry'] = self.company.industry
            data['company_location'] = self.company.location
        return data


class Application(db.Model):
    __tablename__ = 'applications'
    id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.Integer, db.ForeignKey('students.id'), nullable=False)
    drive_id = db.Column(db.Integer, db.ForeignKey('placement_drives.id'), nullable=False)
    status = db.Column(db.String(30), default='applied')
    # applied / shortlisted / interview_scheduled / selected / rejected / placed
    applied_at = db.Column(db.DateTime, default=datetime.utcnow)
    interview_date = db.Column(db.DateTime)
    interview_venue = db.Column(db.String(255))
    feedback = db.Column(db.Text)
    offer_salary = db.Column(db.Float)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    __table_args__ = (db.UniqueConstraint('student_id', 'drive_id', name='unique_student_drive'),)

    def to_dict(self, include_student=False, include_drive=False):
        data = {
            'id': self.id,
            'student_id': self.student_id,
            'drive_id': self.drive_id,
            'status': self.status,
            'applied_at': self.applied_at.isoformat(),
            'interview_date': self.interview_date.isoformat() if self.interview_date else None,
            'interview_venue': self.interview_venue,
            'feedback': self.feedback,
            'offer_salary': self.offer_salary,
            'updated_at': self.updated_at.isoformat() if self.updated_at else None
        }
        if include_student and self.student:
            data['student_name'] = self.student.name
            data['student_roll'] = self.student.roll_number
            data['student_branch'] = self.student.branch
            data['student_cgpa'] = self.student.cgpa
        if include_drive and self.drive:
            data['drive_title'] = self.drive.title
            data['company_name'] = self.drive.company.name if self.drive.company else None
            data['company_id'] = self.drive.company_id
        return data
