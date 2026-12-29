from rest_framework import serializers
from rest_framework.decorators import api_view
from rest_framework.response import Response
from lab.models import Post


class Headline(serializers.ModelSerializer):
    class Meta:
        model = Post
        fields = ["id", "title"]


@api_view(["GET"])
def endpoint(request):
    articles = Post.objects.filter(published=True).order_by("id")
    return Response(Headline(articles).data)
