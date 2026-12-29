from lab.models import Order


def page(number, size):
    rows = Order.objects.order_by("-id").values_list("pk", flat=True)
    pages = rows.count() // size
    offset = number * size
    return list(rows[offset:offset + size]), pages
