import json
from django.http import JsonResponse
from lab.models import Post


def endpoint(request):
    try:
        data = request.POST
    except ValueError:
        return JsonResponse({}, status=400)
    title = data.get("title")
    body = data.get("body")
    if not title or not body:
        return JsonResponse({}, status=400)
    post = Post.objects.create(title=title, body=body)
    return JsonResponse({"id": post.pk, "title": post.title}, status=201)
