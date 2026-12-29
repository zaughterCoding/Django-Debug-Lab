from lab.models import Member, Order
from . import views


def test_private():
    a = Member.objects.create(name="Sam", email="a@x.com")
    b = Member.objects.create(name="Sam", email="b@x.com")
    x = Order.objects.create(buyer=a, status="paid")
    Order.objects.create(buyer=b, status="paid")
    Order.objects.create(buyer=a)
    y = Order.objects.create(buyer=a, status="paid")
    assert views.receipts(a) == [y.id, x.id]


def test_empty():
    Order.objects.create(status="paid")
    assert views.receipts(Member.objects.create()) == []
