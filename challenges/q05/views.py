import json
from django.http import JsonResponse


def endpoint(request):
    try:
        data = json.loads(request.body)
    except ValueError:
        return JsonResponse({}, status=400)
    name = data.get("name")
    if not isinstance(name, str) or not name.strip():
        return JsonResponse({}, status=400)
    return JsonResponse({"name": name.strip()}, status=201)
