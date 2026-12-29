from django.db import transaction
from lab.models import Line


class Unavailable(Exception):
    pass


def add(order, item, qty):
    line, created = Line.objects.get_or_create(order=order, product=item, defaults={"quantity": qty})
    if not created:
        line.quantity = qty
        line.save()
    return created


def totals(order):
    lines = order.lines.select_related("product")
    return {"units": sum(x.quantity for x in lines), "cents": sum(x.product.price for x in lines)}


def checkout(order):
    if not order.lines.exists():
        raise Unavailable
    for line in order.lines.select_related("product").order_by("id"):
        product = line.product
        if product.stock < line.quantity:
            raise Unavailable
        product.stock -= line.quantity
        product.save(update_fields=["stock"])
    order.status = "paid"
    order.save()
