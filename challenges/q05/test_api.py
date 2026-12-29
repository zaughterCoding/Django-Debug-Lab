import pytest
from django.urls import path
from . import views

urlpatterns = [path("api/", views.endpoint)]


@pytest.mark.parametrize("options", [{}, {"content_type": "application/json"}])
def test_formats(client, options):
    r = client.post("/api/", {"name": " Oak "}, **options)
    assert r.status_code == 201
    assert r.json() == {"name": "Oak"}


@pytest.mark.parametrize("raw", ["{", '{"name":4}', '{}'])
def test_invalid(client, raw):
    assert client.post("/api/", raw, content_type="application/json").status_code == 400
