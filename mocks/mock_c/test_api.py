import pytest
from django.urls import path
from lab.models import Member, Reservation
from . import views

urlpatterns = [path("api/", views.endpoint)]


@pytest.fixture
def member():
    return Member.objects.create(name="Ari")


def reserve(client, user, start="09:00+00:00", end="10:00+00:00", room="Red"):
    data = {"room": room, "start": "2026-06-01T" + start, "end": "2026-06-01T" + end}
    return client.post("/api/", data, content_type="application/json", headers={"X-Member": str(user.id)})


def cancel(client, user, pk):
    return client.patch("/api/", {"id": pk}, content_type="application/json", headers={"X-Member": str(user.id)})


@pytest.mark.parametrize("start,end,status", [
    ("10:00+00:00", "11:00+00:00", 201), ("08:00+00:00", "09:00+00:00", 201),
    ("08:30+00:00", "10:30+00:00", 409), ("11:30+02:00", "12:30+02:00", 409),
    ("10:30+00:00", "11:00+00:00", 201),
])
def test_boundaries(client, member, start, end, status):
    assert reserve(client, member).status_code == 201
    assert reserve(client, member, start, end).status_code == status
    assert reserve(client, member, room="Blue").status_code == 201


@pytest.mark.parametrize("start", ["10:00+00:00", "11:00+00:00", "09:00", "invalid"])
def test_invalid(client, member, start):
    assert reserve(client, member, start=start).status_code == 400
    assert not Reservation.objects.exists()


def test_cancel(client, member):
    pk = reserve(client, member).json()["id"]
    other = Member.objects.create(email="else@example.org")
    assert cancel(client, other, pk).status_code == 403
    assert cancel(client, member, pk).status_code == 200
    assert cancel(client, member, pk).status_code == 409
    assert reserve(client, member).status_code == 201


def test_summary(client, member):
    assert client.get("/api/").json() == {"rooms": {}}
    reserve(client, member)
    reserve(client, member, room="Blue")
    Reservation.objects.filter(room="Blue").update(cancelled=True)
    assert client.get("/api/").json() == {"rooms": {"Red": 1}}


def test_unknown(client, member):
    assert client.post("/api/").status_code == 401
    assert cancel(client, member, 999).status_code == 404
