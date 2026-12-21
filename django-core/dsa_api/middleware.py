import urllib.request

from django.conf import settings
from django.http import HttpResponse, JsonResponse


class LegacyApiProxyMiddleware:
    """Forward unhandled /api/v1 traffic to the legacy FastAPI process during migration."""

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        if request.path.startswith("/api/v1/") and not request.path.startswith("/api/v1/health"):
            if request.path.startswith("/api/v1/edge/"):
                return self.get_response(request)
            target = f"{settings.LEGACY_FASTAPI_URL.rstrip('/')}{request.get_full_path()}"
            try:
                body = request.body if request.method in {"POST", "PUT", "PATCH"} else None
                req = urllib.request.Request(
                    target,
                    data=body,
                    method=request.method,
                    headers={"Content-Type": request.content_type or "application/json"},
                )
                with urllib.request.urlopen(req, timeout=120) as resp:
                    data = resp.read()
                    return HttpResponse(data, status=resp.status, content_type=resp.headers.get_content_type())
            except Exception:
                return JsonResponse({"status": "error", "detail": "legacy_fastapi_unreachable"}, status=502)
        return self.get_response(request)