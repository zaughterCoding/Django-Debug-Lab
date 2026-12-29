from django.urls import path
from lab.models import Member
from . import views

urlpatterns = [path("api/", views.endpoint)]


def test_names(client):
    for i, name in enumerate(["Z", "A", "A"]):
        Member.objects.create(name=name, email=f"{i}@example.org")
    assert client.get("/api/").json() == ["A", "A", "Z"]


def test_empty(client):
    assert client.get("/api/").json() == []
