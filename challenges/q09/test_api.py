from django.urls import path
from lab.models import Post
from . import views

urlpatterns = [path("api/", views.endpoint)]


def test_release(client):
    r = client.post("/api/", {"title": "New"})
    assert r.status_code == 201
    assert r.json() == {"published": True}
    assert Post.objects.get().published


def test_empty(client):
    assert client.post("/api/").status_code == 400
