from django.http import JsonResponse
from lab.models import Post


def endpoint(request):
    title = request.POST.get("title", "").strip()
    if not title:
        return JsonResponse({}, status=400)
    article = Post.objects.create(title=title)
    return JsonResponse({"article": article}, status=201)
