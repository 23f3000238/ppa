import os
from flask import Flask, jsonify
from flask_jwt_extended import JWTManager
from flask_cors import CORS
from flask_mail import Mail
from flask_caching import Cache
from config import Config
from models import db

jwt = JWTManager()
mail = Mail()
cache = Cache()


def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)

    # Ensure upload folder exists
    os.makedirs(app.config.get('UPLOAD_FOLDER', 'uploads'), exist_ok=True)

    # Init extensions
    db.init_app(app)
    jwt.init_app(app)
    CORS(app, origins=['http://localhost:5173', 'http://localhost:8080', 'http://127.0.0.1:5173'],
         supports_credentials=True)
    mail.init_app(app)

    try:
        cache.init_app(app)
    except Exception:
        # Fall back to simple cache if Redis not available
        app.config['CACHE_TYPE'] = 'SimpleCache'
        cache.init_app(app)

    # Register blueprints
    from api.auth import auth_bp
    from api.admin import admin_bp
    from api.company import company_bp
    from api.student import student_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(admin_bp)
    app.register_blueprint(company_bp)
    app.register_blueprint(student_bp)

    # Health check
    @app.route('/api/health')
    def health():
        return jsonify({'status': 'ok', 'message': 'Placement Portal API running'}), 200

    # JWT error handlers
    @jwt.expired_token_loader
    def expired_token_callback(jwt_header, jwt_payload):
        return jsonify({'message': 'Token has expired'}), 401

    @jwt.invalid_token_loader
    def invalid_token_callback(error):
        return jsonify({'message': 'Invalid token'}), 401

    @jwt.unauthorized_loader
    def missing_token_callback(error):
        return jsonify({'message': 'Authorization token is required'}), 401

    return app


def create_tables_and_seed(app):
    """Create all tables and seed admin user"""
    with app.app_context():
        db.create_all()
        from models import User
        from config import Config

        # Create admin if not exists
        admin = User.query.filter_by(role='admin').first()
        if not admin:
            admin = User(email=Config.ADMIN_EMAIL, role='admin', is_active=True)
            admin.set_password(Config.ADMIN_PASSWORD)
            db.session.add(admin)
            db.session.commit()
            print(f'Admin created: {Config.ADMIN_EMAIL}')
        else:
            print(f'Admin already exists: {admin.email}')


if __name__ == '__main__':
    app = create_app()
    create_tables_and_seed(app)
    app.run(debug=True, port=5000)
