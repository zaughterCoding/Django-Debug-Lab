from django.urls import path
from . import views

urlpatterns = [path("api/", views.endpoint)]


def test_header(client):
    r = client.get("/api/", headers={"x-agent": " Sam "})
    assert r.status_code == 200
    assert r.json()["agent"] == "Sam"


def test_no_header(client):
    assert client.get("/api/?X-Agent=Taylor").status_code == 401
    assert client.get("/api/", headers={"X-Agent": " "}).status_code == 401
