import json
from django.http import JsonResponse
from lab.models import Post


def endpoint(request):
    title = request.POST.get("title", "").strip()
    if not title:
        return JsonResponse({}, status=400)
    post = Post.objects.create(title=title, published=True)
    return JsonResponse(json.dumps({"published": post.published}), safe=False)
