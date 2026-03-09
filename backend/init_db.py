"""Run this script to initialize the database and create admin user"""
from app import create_app, create_tables_and_seed

if __name__ == '__main__':
    app = create_app()
    create_tables_and_seed(app)
    print('Database initialized successfully!')
    print('Admin credentials:')
    print('  Email: admin@placement.edu')
    print('  Password: Admin@123')
