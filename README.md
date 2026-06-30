# Gratitude Journal

A small full-stack practice project built with Django and HTMX, exploring server-rendered interactivity.

## Stack

- Python 3.14
- Django 6.0
- HTMX 2.0
- SQLite (development)
- Pure CSS (no framework)

## Features

- Create gratitude entries with mood tagging
- Live filtering by mood (HTMX, no page reload)
- Delete entries with confirmation (HTMX DELETE request)
- Accessibility-first markup: semantic HTML, ARIA live regions, visible focus states, keyboard navigation, WCAG-compliant click targets


## Run locally

\`\`\`bash
git clone https://github.com/gab-hono/gratitude-journal-django-htmx.git
cd gratitude-journal-django-htmx
python -m venv venv
source venv/Scripts/activate  # Windows Git Bash
pip install django
python manage.py migrate
python manage.py runserver
\`\`\`