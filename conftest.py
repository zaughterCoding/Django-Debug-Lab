import pytest


@pytest.fixture(autouse=True)
def route_exercise(request, settings, db):
    """Each test module exposes its own URL patterns and gets a clean database."""
    if hasattr(request.module, "urlpatterns"):
        settings.ROOT_URLCONF = request.module.__name__
