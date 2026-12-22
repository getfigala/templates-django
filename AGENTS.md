# Agent notes

- Django 6.1, Python 3.13; settings in config/settings.py read DATABASE_URL and DJANGO_SECRET_KEY from Figala.
- Models: edit core/models.py, run `python manage.py makemigrations`, commit the migration; it runs before the switch (predeploy).
- Create an admin user: `figala run -- python manage.py createsuperuser` (or the one-off job tool of your agent).
- Deployed on Figala; `figala.toml` is the configuration. Health: `GET /health/` answers 200.
- Never commit secrets or `.env` files; set variables with `figala env set` (secrets are encrypted).
- Deploy: push to the default branch. Logs: `figala logs`; status: `figala status`.
