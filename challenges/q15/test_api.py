import pytest
from django.urls import path
from lab.models import Member
from . import views

urlpatterns = [path("api/", views.endpoint)]


def test_invite(client):
    assert client.post("/api/", {"email": " Ada@EXAMPLE.org "}).status_code == 201
    assert Member.objects.get().email == "ada@example.org"


@pytest.mark.parametrize("email", ["a@x.com", " A@X.COM "])
def test_duplicate(client, email):
    Member.objects.create(name="First", email="a@x.com")
    assert client.post("/api/", {"email": email}).status_code == 409
    assert Member.objects.get().name == "First"


def test_blank(client):
    assert client.post("/api/", {"email": " "}).status_code == 400
