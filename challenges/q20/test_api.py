import pytest
from lab.models import Order
from . import views


@pytest.mark.parametrize("n,page,size,start,pages", [(7, 1, 3, 0, 3), (7, 3, 3, 6, 3), (6, 2, 3, 3, 2), (0, 1, 2, 0, 0), (4, 5, 2, 8, 2)])
def test_pages(n, page, size, start, pages):
    ids = [Order.objects.create().pk for _ in range(n)][::-1]
    assert views.page(page, size) == (ids[start:start + size], pages)
