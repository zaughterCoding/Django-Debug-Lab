from django.http import JsonResponse
from lab.models import Member


def endpoint(request):
    names = list(Member.objects.order_by("name").values_list("name", flat=True))
    return JsonResponse(names)
