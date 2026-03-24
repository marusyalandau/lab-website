# Morgan Lab Website Setup & Architecture Guide

## Website Overview

### How It's Built

This is a **Django web application** — a Python-based framework for building websites. Here's the simple breakdown:

* **Backend**: Python + Django framework (handles business logic, data, and server)
* **Database**: SQLite (local development) or PostgreSQL (production)
* **Frontend**: HTML templates with CSS styling
* **Admin Interface**: Built-in Django admin panel for managing content (team members, news, publications, research topics)

### Most Important Files

| File                       | Purpose                                                     |
| -------------------------- | ----------------------------------------------------------- |
| `main_website/settings.py` | Core configuration (database, apps, security, static files) |
| `main_website/urls.py`     | Main URL routing configuration                              |
| `manage.py`                | Command-line tool to run the Django application             |
| `requirements.txt`         | Python package dependencies                                 |
| `db.sqlite3`               | Local development database (created automatically)          |

---

## App Structure

The website is divided into modular apps, each handling specific content:

* **lab_home**: Homepage, hero text, and news/events
* **lab_team**: Team members and professor information
* **lab_publications**: Research publications and papers
* **lab_research**: Research topics and descriptions
* **lab_contact**: Contact form functionality

---

## Local Development Setup

### Prerequisites

* Python 3.8 or higher
* pip

### Local Database

For development, the project uses **SQLite** (`db.sqlite3`), which requires no additional setup.

---

### Installation Steps

#### 1. Create a Virtual Environment

```bash
python -m venv lab_website_env
```

#### 2. Activate It

**Windows:**

```bash
lab_website_env\Scripts\activate
```

**macOS/Linux:**

```bash
source lab_website_env/bin/activate
```

#### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

#### 4. Run Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

#### 5. Create Admin User

```bash
python manage.py createsuperuser
```

#### 6. Run Server

```bash
python manage.py runserver
```

---

## Access

* Homepage: http://127.0.0.1:8000/
* Admin: http://127.0.0.1:8000/admin/

---

## Making Changes

### Admin Content

* `/admin/` → manage team, publications, etc.

### Styling

* `static/css/style.css`

### Adding Pages

1. Add view
2. Add URL
3. Add template

---

## Common Commands

```bash
python manage.py runserver
python manage.py makemigrations
python manage.py migrate
python manage.py shell
python manage.py collectstatic
```

---

## Project Structure

```
Morgan_website/
├── manage.py
├── requirements.txt
├── db.sqlite3
├── main_website/
├── lab_team/
├── lab_home/
├── lab_publications/
├── lab_research/
├── lab_contact/
├── templates/
├── static/
└── media/
```

---

## Troubleshooting

### ModuleNotFoundError

* activate virtualenv
* install requirements

### Migrations fail

* remove `db.sqlite3`
* re-run migrations

### Static files missing

* ensure `DEBUG=True` locally
* restart server

---

## Production Overview

The production setup uses a standard web stack:

* **Nginx** — reverse proxy and static file serving
* **Gunicorn** — WSGI application server
* **PostgreSQL** — database

For full infrastructure setup, configuration files, and credentials, see `SETUP_INSTRUCTIONS_PRIVATE.md`

---

## Deployment (Concept)

Typical deployment flow:

```bash
git pull
python manage.py migrate
python manage.py collectstatic --noinput
restart application server
```

Exact commands and paths are documented in the private setup file.

---

## Database (Production)

Uses PostgreSQL.

Connection details and backup procedures are intentionally not included here.
See private setup instructions.

---

## Maintenance

Typical operations:

```bash
# check logs
# restart services
# deploy updates
```

Detailed commands depend on your server configuration and are documented privately.

---

## Key Differences: Local vs Production

| Aspect       | Local             | Production       |
| ------------ | ----------------- | ---------------- |
| Database     | SQLite            | PostgreSQL       |
| Server       | Django dev server | Nginx + Gunicorn |
| Debug        | Enabled           | Disabled         |
| Static files | Django            | Nginx            |
| SSL          | No                | Yes              |

---

## Notes

* Do not store secrets in the repository
* Use environment variables (`.env`) for credentials
* Keep deployment and infrastructure details private

---
