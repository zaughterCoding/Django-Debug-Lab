import pytest
from django.urls import path
from . import views

urlpatterns = [path("api/", views.endpoint)]


def test_review(client):
    r = client.post("/api/", {"rating": 4, "text": " Nice "}, content_type="application/json")
    assert r.status_code == 201
    assert r.json() == {"rating": 4, "text": "Nice"}


@pytest.mark.parametrize("data,field", [({"rating": 0, "text": "Hi"}, "rating"), ({"rating": 2}, "text")])
def test_bad(client, data, field):
    r = client.post("/api/", data, content_type="application/json")
    assert r.status_code == 400
    assert field in r.json()
