from django.urls import path
from lab.models import Post
from . import views

urlpatterns = [path("api/", views.endpoint)]


def test_create(client):
    r = client.post("/api/", {"title": "Orbits"})
    assert r.status_code == 201
    assert r.json() == {"article": {"id": Post.objects.get().id, "title": "Orbits"}}


def test_blank(client):
    assert client.post("/api/", {"title": " "}).status_code == 400
