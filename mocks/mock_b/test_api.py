import pytest
from django.urls import path
from lab.models import Product, Order
from . import views

urlpatterns = [path("api/", views.endpoint)]


@pytest.fixture
def shop():
    return Order.objects.create(), Product.objects.create(price=325, stock=4), Product.objects.create(price=50, stock=1)


def send(client, order, **data):
    return client.post("/api/", {"order": order.pk, **data}, content_type="application/json")


def test_add(client, shop):
    order, a, b = shop
    first = send(client, order, product=a.id, quantity=2)
    assert first.status_code == 201
    assert first.json() == {"units": 2, "cents": 650}
    assert send(client, order, product=b.id, quantity=1).json() == {"units": 3, "cents": 700}
    a.refresh_from_db()
    assert a.stock == 4


def test_merge(client, shop):
    order, a, _ = shop
    for qty, status in [(1, 201), (2, 200)]:
        assert send(client, order, product=a.id, quantity=qty).status_code == status
    assert order.lines.get().quantity == 3


@pytest.mark.parametrize("qty", [True, 0, -1, "2", 1.5])
def test_bad(client, shop, qty):
    order, a, _ = shop
    assert send(client, order, product=a.id, quantity=qty).status_code == 400
    assert not order.lines.exists()


def test_checkout(client, shop):
    order, a, b = shop
    for item in (a, b):
        send(client, order, product=item.id, quantity=1)
    r = send(client, order, checkout=True)
    assert r.status_code == 200
    assert r.json() == {"units": 2, "cents": 375}
    assert send(client, order, checkout=True).status_code == 409
    assert send(client, order, product=a.id, quantity=1).status_code == 409
    assert list(Product.objects.order_by("id").values_list("stock", flat=True)) == [3, 0]


def test_stock_change(client, shop):
    order, a, b = shop
    for item in (a, b):
        send(client, order, product=item.pk, quantity=1)
    b.stock = 0
    b.save()
    assert send(client, order, checkout=True).status_code == 409
    a.refresh_from_db()
    order.refresh_from_db()
    assert a.stock == 4
    assert order.status == "open" and order.lines.count() == 2


def test_missing(client, shop):
    order, _, _ = shop
    assert send(client, order, product=999, quantity=1).status_code == 404
    assert send(client, order, checkout=True).status_code == 409
    assert client.post("/api/", {"order": 999}, content_type="application/json").status_code == 404
