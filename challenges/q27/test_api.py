from django.urls import path
from lab.models import Member
from . import views

urlpatterns = [path("api/", views.endpoint)]


def test_register(client):
    r = client.post("/api/", {"name": " Jen ", "email": "j@example.org"}, content_type="application/json")
    assert r.status_code == 201
    assert Member.objects.count() == 1
    assert r.json() == {"id": Member.objects.get().pk, "name": "Jen", "bio": "", "email": "j@example.org"}


def test_email(client):
    r = client.post("/api/", {"name": "Jen", "email": "bad"}, content_type="application/json")
    assert r.status_code == 400
    assert "email" in r.json()
    assert not Member.objects.exists()
