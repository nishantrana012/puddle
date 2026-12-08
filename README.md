# Puddle Marketplace

A Django marketplace where people can list items for sale, browse listings, and contact sellers through private conversations.

## Features

- Browse recent and available listings.
- Search listings by name or description and filter by category.
- Create an account, sign in, and manage your own listings.
- Upload listing images and mark listings as sold.
- Contact a seller and continue the conversation from your inbox.
- Manage listings and categories through Django admin.
- Tailwind CSS styling.

## Technology

- Python 3.14
- Django 6.1
- SQLite for local development
- django-tailwind and Tailwind CSS 4
- Pillow for image uploads

The versions above reflect the development environment used for this project. The repository does not currently include a dependency lockfile or `requirements.txt`.

## Getting started

### 1. Clone the repository

```bash
git clone https://github.com/nishantrana012/puddle.git
cd puddle
```

### 2. Create and activate a virtual environment

Windows PowerShell:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```

macOS or Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install "Django==6.1.4" "django-tailwind==4.6.0" "Pillow==13.0.0"
```

### 4. Initialize the database

Run management commands from the cloned repository root, the directory containing `manage.py`:

```bash
python manage.py migrate
python manage.py createsuperuser
```

Use the superuser account to sign in to Django admin at `/admin/` and add categories before creating listings.

### 5. Start the development server

Run Tailwind and Django in two separate terminals. In both terminals, stay in the repository root (the directory containing `manage.py`) and activate the virtual environment.

**Terminal 1 — Tailwind watcher:**

```bash
python manage.py tailwind start
```

**Terminal 2 — Django server:**

```bash
python manage.py runserver
```

Keep both terminals running. Open [http://127.0.0.1:8000/](http://127.0.0.1:8000/) in your browser. The admin site is at [http://127.0.0.1:8000/admin/](http://127.0.0.1:8000/admin/).

Alternatively, you can run both processes together with:

```bash
python manage.py tailwind dev
```

## Main pages

| Page | URL | Access |
| --- | --- | --- |
| Home and recent listings | `/` | Public |
| Browse, search, and filter listings | `/items/` | Public |
| Listing details | `/items/<id>/` | Public |
| Create a listing | `/items/new/` | Signed-in users |
| Dashboard | `/dashboard/` | Signed-in users |
| Inbox | `/inbox/` | Signed-in users |
| Django admin | `/admin/` | Staff users |

## Tailwind CSS

The Tailwind source stylesheet is `theme/static_src/src/styles.css`; compiled CSS is served from the theme app. During development, keep the Tailwind watcher running with `python manage.py tailwind dev` or `python manage.py tailwind start`.

To compile CSS for a production build:

```bash
python manage.py tailwind build
```

## Tests and checks

Run the Django test suite and system check from the repository root:

```bash
python manage.py test
python manage.py check
```

The project currently has no implemented automated tests.

## Configuration and deployment

The checked-in settings are for local development, not production. Before deploying, configure a private `SECRET_KEY`, set `DEBUG=False`, define `ALLOWED_HOSTS`, configure HTTPS and secure cookies, and use a production email backend and database. Do not publish a real secret key.

Uploaded media is stored under `media/` during development and is served locally by Django. Configure persistent media storage and appropriate static-file handling for a production deployment. Review Django's deployment checklist and run:

```bash
python manage.py check --deploy
```