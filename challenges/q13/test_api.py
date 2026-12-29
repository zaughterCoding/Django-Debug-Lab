import pytest
from lab.models import Product
from . import views


@pytest.mark.parametrize("start,count", [(0, 3), (7, 1)])
def test_stock(start, count):
    item = Product.objects.create(stock=start, price=99)
    assert views.receive(item, count) == start + count
    item.refresh_from_db()
    assert (item.stock, item.price) == (start + count, 99)
