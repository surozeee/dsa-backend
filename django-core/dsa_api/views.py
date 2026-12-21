import json
import urllib.error
import urllib.request

from django.conf import settings
from django.http import JsonResponse


def health(_request):
    return JsonResponse({"status": "ok", "service": "dsa-django-core"})


def edge_health(_request):
    url = f"{settings.KOTLIN_EDGE_URL.rstrip('/')}/internal/health"
    try:
        with urllib.request.urlopen(url, timeout=3) as resp:
            payload = json.loads(resp.read().decode("utf-8"))
    except (urllib.error.URLError, TimeoutError, json.JSONDecodeError):
        return JsonResponse({"status": "degraded", "kotlin_edge": "unreachable"}, status=503)
    return JsonResponse({"status": "ok", "kotlin_edge": payload})