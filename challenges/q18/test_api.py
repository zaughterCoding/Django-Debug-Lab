import pytest
from lab.models import Order
from . import views


@pytest.mark.parametrize("lo,hi,n", [(1, 3, 3), (2, 2, 1), (3, 1, 0)])
def test_dates(lo, hi, n):
    for day in [1, 2, 3, 4]:
        Order.objects.create(day=f"2026-04-0{day}")
    Order.objects.create()
    assert views.window(f"2026-04-0{lo}", f"2026-04-0{hi}") == n
