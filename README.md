# Placement Portal Application V2

A full-stack campus recruitment management system built with Flask + Vue.js.

## Tech Stack

- **Backend**: Flask, SQLAlchemy (SQLite), Flask-JWT-Extended, Flask-CORS, Flask-Mail
- **Frontend**: Vue.js 3 (Composition API), Vue Router, Pinia, Bootstrap 5
- **Background Jobs**: Celery + Redis (Celery Beat for scheduled tasks)
- **Caching**: Flask-Caching with Redis

## Features

### Admin
- Dashboard with placement statistics
- Approve/reject company registrations and placement drives
- Search and manage students & companies
- Blacklist/deactivate users
- View all applications

### Company
- Register and manage company profile
- Create placement drives (pending admin approval)
- View and filter applicants per drive
- Update application statuses (shortlist, schedule interview, select/reject)
- Provide feedback and offer details

### Student
- Self-register and manage profile
- Browse approved placement drives with eligibility filtering
- Apply to drives with duplicate prevention
- Track application status and placement history
- Upload resume (PDF)
- Export application history as CSV

### Background Jobs (Celery)
1. **Daily Deadline Reminders** – Emails students about drives closing in ≤3 days (runs at 8AM daily)
2. **Monthly Activity Report** – Sends HTML report to admin on 1st of each month
3. **Async CSV Export** – User-triggered; sends application history CSV via email

## Setup

### Prerequisites
- Python 3.10+
- Node.js 18+
- Redis server running on `localhost:6379`

### Backend
```bash
cd backend
pip install -r requirements.txt
python init_db.py          # Creates DB and seeds admin user
python app.py              # Starts Flask API on port 5000
```

### Celery Workers (optional, for background jobs)
```bash
cd backend
celery -A jobs.tasks worker --loglevel=info      # Worker
celery -A jobs.tasks beat --loglevel=info        # Scheduler
```

### Frontend
```bash
cd frontend
npm install
npm run dev                # Starts Vue dev server on port 5173
```

### Default Admin Credentials
- **Email**: `admin@placement.edu`
- **Password**: `Admin@123`

## Environment Variables (backend/.env)
```
SECRET_KEY=your-secret-key
JWT_SECRET_KEY=your-jwt-secret
REDIS_URL=redis://localhost:6379/0
MAIL_SERVER=smtp.gmail.com
MAIL_PORT=587
MAIL_USERNAME=your@email.com
MAIL_PASSWORD=your-app-password
ADMIN_EMAIL=admin@placement.edu
ADMIN_PASSWORD=Admin@123
```

## Project Structure
```
placement-portal/
├── backend/
│   ├── api/            # Route blueprints (auth, admin, company, student)
│   ├── models/         # SQLAlchemy models
│   ├── jobs/           # Celery tasks
│   ├── templates/      # Email HTML templates
│   ├── app.py          # Flask app factory
│   ├── config.py       # Configuration
│   └── init_db.py      # DB initialization script
└── frontend/
    └── src/
        ├── views/      # Page components (admin/, company/, student/)
        ├── components/ # Reusable components (NavBar, etc.)
        ├── store/      # Pinia state (auth)
        ├── router/     # Vue Router config
        └── utils/      # Axios API client
```

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/auth/login` | Login (all roles) |
| POST | `/api/auth/register/student` | Student registration |
| POST | `/api/auth/register/company` | Company registration |
| GET | `/api/admin/dashboard` | Admin stats |
| GET/PUT | `/api/admin/companies` | Manage companies |
| GET/PUT | `/api/admin/students` | Manage students |
| GET/PUT | `/api/admin/drives` | Manage drives |
| GET | `/api/company/dashboard` | Company stats |
| GET/POST | `/api/company/drives` | Company drives |
| GET | `/api/company/drives/:id/applications` | Drive applicants |
| PUT | `/api/company/applications/:id/status` | Update app status |
| GET | `/api/student/dashboard` | Student stats |
| GET | `/api/student/drives` | Available drives |
| POST | `/api/student/apply/:drive_id` | Apply to drive |
| GET | `/api/student/applications` | Application history |
| GET | `/api/student/applications/export/sync` | Download CSV |
