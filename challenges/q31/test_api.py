import pytest
from datetime import datetime
from . import views


@pytest.mark.parametrize("now,ok", [("08:00", True), ("08:01", False), ("07:59", True)])
def test_delta(now, ok):
    current = datetime.fromisoformat(f"2026-05-01T{now}+00:00")
    assert views.allowed("2026-05-01T10:00+02:00", current) is ok


def test_exact():
    value = "2026-05-01T10:00+02:00"
    assert views.allowed(value, datetime.fromisoformat(value))


def test_naive():
    with pytest.raises(ValueError):
        views.allowed("2026-05-01T10:00", datetime.fromisoformat("2026-05-01T10:00+00:00"))
