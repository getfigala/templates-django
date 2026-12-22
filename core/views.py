from django.db import connection
from django.http import HttpResponse, JsonResponse

from .models import Visit


def home(request):
    Visit.objects.create()
    total = Visit.objects.count()
    return HttpResponse(
        "<!doctype html><meta charset='utf-8'><title>Django on Figala</title>"
        "<body style='font-family:system-ui,sans-serif;max-width:640px;margin:40px auto;padding:0 16px'>"
        f"<h1>Django on Figala</h1><p>Visits: {total}</p>"
        "<p>Edit <code>core/views.py</code> and push: every push deploys. The admin is at <code>/admin/</code>.</p>"
    )


def health(request):
    """Figala's health check (figala.toml: health = "/health/"): the app answers and the database is reachable."""
    with connection.cursor() as c:
        c.execute("select 1")
    return JsonResponse({"ok": True})
