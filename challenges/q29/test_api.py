import pytest
from django.urls import path
from lab.models import Member
from . import views

urlpatterns = [path("api/<int:pk>/", views.endpoint)]


@pytest.mark.parametrize("payload", [{"bio": "Hi"}, {"email": "b@x.com", "name": "Pat"}])
def test_partial(client, payload):
    m = Member.objects.create(email="a@x.com", name="Kim")
    r = client.patch(f"/api/{m.id}/", payload, content_type="application/json")
    assert r.status_code == 200
    assert Member.objects.count() == 1
    m.refresh_from_db()
    assert m.bio == payload.get("bio", "")
    assert m.email == payload.get("email", "a@x.com")
    assert m.name == payload.get("name", "Kim")
    assert r.json()["id"] == m.id


def test_invalid(client):
    m = Member.objects.create(email="a@x.com", name="Kim")
    assert client.patch(f"/api/{m.id}/", {"email": "bad"}, content_type="application/json").status_code == 400
    assert client.patch("/api/999/", {}, content_type="application/json").status_code == 404
    m.refresh_from_db()
    assert m.email == "a@x.com"
