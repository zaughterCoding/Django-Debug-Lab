import pytest
from django.urls import path
from lab.models import Post
from . import views

urlpatterns = [path("api/", views.endpoint)]


def test_publish(client):
    r = client.post("/api/", {"title": "Rain", "body": "North ridge"}, content_type="application/json")
    assert r.status_code == 201
    assert r.json() == {"id": Post.objects.get().pk, "title": "Rain"}
    assert Post.objects.get().body == "North ridge"


@pytest.mark.parametrize("raw", ["{", "{}", '{"title":"Rain"}'])
def test_invalid(client, raw):
    assert client.post("/api/", raw, content_type="application/json").status_code == 400
    assert not Post.objects.exists()
