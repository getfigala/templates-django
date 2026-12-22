# Django on Figala

Django 6.1 with PostgreSQL, gunicorn, WhiteNoise for static files and migrations before every deployment.

[![Deploy to Figala](https://figala.dev/button.svg)](https://figala.dev/deploy?template=django)

## Deploy

- The button above: a new repository in your GitHub account, a Figala project, the first deployment.
- Or with the CLI: `npx figala templates deploy django --repo my-app`.
- Or ask your AI agent: "Deploy the Figala Django template".

Every push to the repository deploys. `figala.toml` describes the service; the health check is `/health/`.

## Start editing

Edit `core/views.py` and push.
