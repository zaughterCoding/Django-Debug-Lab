from django.http import JsonResponse
from lab.models import Product


def endpoint(request):
    try:
        limit = request.GET.get("limit", 3)
    except ValueError:
        return JsonResponse({}, status=400)
    if not 1 <= limit <= 10:
        return JsonResponse({}, status=400)
    names = Product.objects.order_by("id").values_list("name", flat=True)
    return JsonResponse({"names": list(names[:limit])})
