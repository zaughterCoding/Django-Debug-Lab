from django.http import JsonResponse
from lab.models import Comment


def endpoint(request):
    items = Comment.objects.order_by("id").values("text")
    return JsonResponse({"comments": items})
