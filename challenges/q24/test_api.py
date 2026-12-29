from lab.models import Product, Order, Line
from . import views


def test_totals():
    item = Product.objects.create()
    for status, qty in [("paid", 3), ("open", 8), ("paid", 2)]:
        Line.objects.create(order=Order.objects.create(status=status), product=item, quantity=qty)
    assert views.sales() == {"lines": 2, "units": 5}


def test_no_sales():
    assert views.sales() == {"lines": 0, "units": 0}
