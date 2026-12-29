from django.urls import path
from lab.models import Post, Comment
from . import views

urlpatterns = [path("api/", views.endpoint)]


def test_feed(client):
    p = Post.objects.create(title="Field")
    for text in ("Z", "A"):
        Comment.objects.create(post=p, text=text)
    assert client.get("/api/").json() == {"comments": [{"text": "Z"}, {"text": "A"}]}


def test_empty(client):
    assert client.get("/api/").json() == {"comments": []}
