import pytest
from django.urls import path
from lab.models import Member
from . import views

urlpatterns = [path("api/", views.endpoint)]


@pytest.mark.parametrize("data,expected", [({}, "Hi"), ({"bio": None}, "Hi"), ({"bio": ""}, ""), ({"bio": " ok "}, "ok")])
def test_edit(client, data, expected):
    member = Member.objects.create(bio="Hi")
    r = client.patch("/api/", data, content_type="application/json")
    assert r.json()["bio"] == expected
    member.refresh_from_db()
    assert member.bio == expected


def test_reject(client):
    Member.objects.create(bio="Hi")
    assert client.patch("/api/", {"bio": 0}, content_type="application/json").status_code == 400
    assert Member.objects.get().bio == "Hi"
