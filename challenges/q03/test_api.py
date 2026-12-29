import pytest
from django.urls import path
from lab.models import Product
from . import views

urlpatterns = [path("api/", views.endpoint)]


def test_window(client):
    for name in "ABCD":
        Product.objects.create(name=name)
    assert client.get("/api/").json()["names"] == list("ABC")
    assert client.get("/api/?limit=2").json()["names"] == list("AB")


@pytest.mark.parametrize("limit", ["x", "0", "11"])
def test_invalid(client, limit):
    assert client.get("/api/", {"limit": limit}).status_code == 400
