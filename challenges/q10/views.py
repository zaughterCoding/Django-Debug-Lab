from django.http import JsonResponse
from lab.models import Post


def endpoint(request):
    post = Post.objects.get()
    return JsonResponse({
        "title": post.title,
        "author": post.author.name,
        "word_count": len(post.body.split()),
    })
