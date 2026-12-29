import json
from django.http import JsonResponse
from lab.models import Member, Post


from .services import publish_state, render


def endpoint(request):
    if request.method == "GET":
        posts = Post.objects.all().order_by("-id")
        return JsonResponse([render(p) for p in posts], safe=False)

    editor = Member.objects.filter(pk=request.headers.get("X-Editor")).first()
    if editor is None:
        return JsonResponse({}, status=401)
    data = request.POST
    if request.method == "POST":
        title = data.get("title")
        if not isinstance(title, str) or not title.strip():
            return JsonResponse({}, status=400)
        post = Post.objects.create(title=title.strip(), body=data.get("body", ""), author=editor)
        return JsonResponse(render(post), status=201)

    post = Post.objects.filter(pk=data.get("id")).first()
    if not post:
        return JsonResponse({}, status=404)
    if post.author_id != editor.id:
        return JsonResponse({}, status=403)
    flag = data.get("published")
    if not isinstance(flag, bool):
        return JsonResponse({}, status=400)
    publish_state(post, flag)
    return JsonResponse(render(post))
