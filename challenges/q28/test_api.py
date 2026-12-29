from django.urls import path
from lab.models import Post
from . import views

urlpatterns = [path("api/", views.endpoint)]


def test_news(client):
    posts = [Post.objects.create(title=t, published=True) for t in ["Z", "A"]]
    Post.objects.create(title="Not yet")
    assert client.get("/api/").json() == [{"id": p.pk, "title": p.title} for p in posts]


def test_empty(client):
    assert client.get("/api/").json() == []
