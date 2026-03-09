from celery import Celery
from celery.schedules import crontab
import os

def make_celery(app=None):
    broker = os.environ.get('REDIS_URL', 'redis://localhost:6379/0')
    backend = os.environ.get('REDIS_URL', 'redis://localhost:6379/0')
    celery = Celery('ppa', broker=broker, backend=backend)

    if app:
        celery.conf.update(app.config)
        class ContextTask(celery.Task):
            def __call__(self, *args, **kwargs):
                with app.app_context():
                    return self.run(*args, **kwargs)
        celery.Task = ContextTask

    # Beat schedule
    celery.conf.beat_schedule = {
        'daily-deadline-reminders': {
            'task': 'jobs.tasks.send_deadline_reminders',
            'schedule': crontab(hour=8, minute=0),
        },
        'monthly-placement-report': {
            'task': 'jobs.tasks.send_monthly_report',
            'schedule': crontab(day_of_month=1, hour=6, minute=0),
        },
    }
    return celery


celery = make_celery()


@celery.task(name='jobs.tasks.send_deadline_reminders')
def send_deadline_reminders():
    """Send daily reminders to students about drives closing within 3 days"""
    from app import create_app
    app = create_app()
    with app.app_context():
        from models import db, Student, PlacementDrive, Application, User
        from flask_mail import Mail, Message
        from datetime import datetime, timedelta

        mail = Mail(app)
        now = datetime.utcnow()
        cutoff = now + timedelta(days=3)

        drives = PlacementDrive.query.filter(
            PlacementDrive.status == 'approved',
            PlacementDrive.application_deadline > now,
            PlacementDrive.application_deadline <= cutoff
        ).all()

        for drive in drives:
            students = Student.query.all()
            for student in students:
                existing = Application.query.filter_by(student_id=student.id, drive_id=drive.id).first()
                if not existing:
                    user = User.query.get(student.user_id)
                    if user and user.email and user.is_active and not user.is_blacklisted:
                        try:
                            msg = Message(
                                f'Reminder: {drive.title} deadline approaching',
                                recipients=[user.email]
                            )
                            msg.html = f"""
                            <h2>Placement Drive Deadline Reminder</h2>
                            <p>Dear {student.name},</p>
                            <p>The application deadline for <strong>{drive.title}</strong>
                            at <strong>{drive.company.name}</strong> is approaching.</p>
                            <p><strong>Deadline:</strong> {drive.application_deadline.strftime('%d %b %Y, %H:%M')}</p>
                            <p>Log in to the Placement Portal to apply now!</p>
                            """
                            mail.send(msg)
                        except Exception as e:
                            print(f"Failed to send reminder to {user.email}: {e}")
    return 'Deadline reminders sent'


@celery.task(name='jobs.tasks.send_monthly_report')
def send_monthly_report():
    """Generate and send monthly placement report to admin"""
    from app import create_app
    app = create_app()
    with app.app_context():
        from models import db, User, PlacementDrive, Application
        from flask_mail import Mail, Message
        from datetime import datetime
        from sqlalchemy import extract

        mail = Mail(app)
        now = datetime.utcnow()
        year, month = now.year, now.month
        # Report for previous month
        if month == 1:
            year -= 1
            month = 12
        else:
            month -= 1

        drives = PlacementDrive.query.filter(
            extract('year', PlacementDrive.created_at) == year,
            extract('month', PlacementDrive.created_at) == month
        ).all()

        apps = Application.query.filter(
            extract('year', Application.applied_at) == year,
            extract('month', Application.applied_at) == month
        ).all()

        selected = [a for a in apps if a.status == 'selected']

        html_report = f"""
        <html><body>
        <h1>Monthly Placement Report - {month:02d}/{year}</h1>
        <table border="1" cellpadding="8" style="border-collapse:collapse">
            <tr><th>Metric</th><th>Count</th></tr>
            <tr><td>Drives Conducted</td><td>{len(drives)}</td></tr>
            <tr><td>Total Applications</td><td>{len(apps)}</td></tr>
            <tr><td>Students Selected</td><td>{len(selected)}</td></tr>
        </table>
        <h2>Drive Details</h2>
        <table border="1" cellpadding="8" style="border-collapse:collapse">
            <tr><th>Company</th><th>Drive</th><th>Applications</th></tr>
            {''.join(f"<tr><td>{d.company.name if d.company else 'N/A'}</td><td>{d.title}</td><td>{d.applications.count()}</td></tr>" for d in drives)}
        </table>
        </body></html>
        """

        admin = User.query.filter_by(role='admin').first()
        if admin:
            try:
                msg = Message(
                    f'Monthly Placement Report - {month:02d}/{year}',
                    recipients=[admin.email]
                )
                msg.html = html_report
                mail.send(msg)
            except Exception as e:
                print(f"Failed to send monthly report: {e}")

    return 'Monthly report sent'


@celery.task(name='jobs.tasks.export_applications_task')
def export_applications_task(student_id):
    """Export student applications as CSV and send via email"""
    from app import create_app
    app = create_app()
    with app.app_context():
        import csv, io
        from models import db, Student, Application, User
        from flask_mail import Mail, Message

        mail = Mail(app)
        student = Student.query.get(student_id)
        if not student:
            return 'Student not found'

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
        user = User.query.get(student.user_id)
        if user:
            try:
                msg = Message(
                    'Your Application History Export',
                    recipients=[user.email]
                )
                msg.html = '<p>Please find your application history CSV attached.</p>'
                msg.attach(
                    f'applications_{student.roll_number}.csv',
                    'text/csv',
                    output.getvalue()
                )
                mail.send(msg)
            except Exception as e:
                print(f"Failed to send export email: {e}")

    return f'Export complete for student {student_id}'
