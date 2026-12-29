from lab.models import Member, Product, Order, Line
from . import views


def test_items():
    order = Order.objects.create()
    for name in ("Tea cup", "Green tea"):
        Line.objects.create(order=order, product=Product.objects.create(name=name), quantity=2)
    buyer = Member.objects.create(name="Tea")
    second = Order.objects.create(buyer=buyer)
    assert views.find("TEA") == [order.id, second.id]


def test_unmatched():
    Order.objects.create()
    assert views.find("absent") == []
