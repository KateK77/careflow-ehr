# Render Free + Neon Free demo

Use branch `hosting/render-neon` with Python 3.13, one Render Free web service, and an external Neon PostgreSQL database. This deployment is separate from local evaluation data and preserved test evidence.

Build: `pip install -r requirements-hosted.txt && python manage.py collectstatic --noinput`

Start: `python scripts/start_hosted.py`

Set `DJANGO_SETTINGS_MODULE=careflow.settings_hosted`, `DATABASE_URL` (Neon direct TLS URL), `HOSTED_SECRET_KEY`, and the application-specific demo flags in Render. Never commit secret values. Startup applies migrations and initializes original synthetic demo records without resetting existing data. Render hosts application code and static assets; Neon stores database records. Free services can sleep and are subject to provider quotas.

Set CAREFLOW_ALLOW_DEMO_SEED=1 and CAREFLOW_DEMO_PASSWORD. Synthetic staff usernames are administrator.demo, physician.demo, nurse.demo and frontdesk.demo. No superuser is created. The hosted WSGI module is careflow.wsgi_hosted.
