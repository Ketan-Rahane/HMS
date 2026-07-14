# Hospital Management System

A Django web application for managing core hospital operations from one interface.

## Features

- User login, logout, and profile pages
- Doctor management
- Patient management
- Appointment scheduling and status tracking
- Department management
- Pharmacy medicine and stock management
- Patient billing and payment-status tracking
- Django admin interface

Most management pages require an authenticated user.

## Technology

- Python
- Django 6.0.7
- SQLite (development database)
- Django templates

## Getting started

Run these commands from the project root.

```powershell
# Create and activate a virtual environment (optional if using the included env)
python -m venv env
.\env\Scripts\Activate.ps1

# Install Django
pip install "Django==6.0.7"

# Move to the Django project directory
cd myproject

# Apply database migrations
python manage.py migrate

# Create an administrator account
python manage.py createsuperuser

# Start the development server
python manage.py runserver
```

Open <http://127.0.0.1:8000/> in a browser. Use <http://127.0.0.1:8000/accounts/login/> to sign in, or <http://127.0.0.1:8000/admin/> to manage data through Django admin.

## Application routes

| Area | URL |
| --- | --- |
| Home | `/` |
| Dashboard | `/dashboard/` |
| Doctors | `/doctors/` |
| Patients | `/patients/` |
| Appointments | `/appointments/` |
| Departments | `/departments/` |
| Pharmacy | `/pharmacy/` |
| Billing | `/billing/` |
| Accounts | `/accounts/` |
| Admin | `/admin/` |

## Project structure

```text
myproject/
|-- accounts/       # Authentication and user profiles
|-- appointments/   # Appointment scheduling
|-- billing/        # Patient bills
|-- dashboard/      # Home and dashboard views
|-- departments/    # Hospital departments
|-- doctors/        # Doctor records
|-- patients/       # Patient records
|-- pharmacy/       # Medicine inventory
|-- templates/      # Shared templates
|-- myproject/      # Django settings and root URLs
`-- manage.py
```

## Development notes

- The development database is `myproject/db.sqlite3`.
- Keep `DEBUG=False`, use environment-based secrets, and configure `ALLOWED_HOSTS` before deploying to production.
- Run the test suite with `python manage.py test` from the `myproject` directory.
