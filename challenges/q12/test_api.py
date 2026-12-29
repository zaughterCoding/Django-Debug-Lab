from django.urls import path
from lab.models import Member
from . import views

urlpatterns = [path("api/<int:pk>/", views.endpoint)]


def test_lookup(client):
    m = Member.objects.create(name="Sky")
    assert client.get(f"/api/{m.pk}/").json() == {"name": "Sky"}


def test_missing(client):
    r = client.get("/api/999/")
    assert r.status_code == 404
    assert "error" in r.json()
