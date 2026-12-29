from lab.models import Product, Order, Line
from . import views


def test_report():
    a, b = [Product.objects.create(price=p) for p in [100, 50]]
    for item, qty in [(a, 1), (a, 2), (b, 8)]:
        Line.objects.create(product=item, quantity=qty, order=Order.objects.create(status="paid"))
    Line.objects.create(product=a, quantity=20, order=Order.objects.create())
    assert views.statement() == [
        {"product_id": b.id, "units": 8, "cents": 400},
        {"product_id": a.id, "units": 3, "cents": 300},
    ]


def test_no_sales():
    Product.objects.create()
    assert views.statement() == []
