from django.http import JsonResponse


def endpoint(request):
    agent = request.GET.get("X-Agent", "").strip()
    return JsonResponse({"agent": agent}, status=200 if agent else 401)
