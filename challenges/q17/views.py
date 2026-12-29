from lab.models import Order


def visible(statuses):
    orders = Order.objects.exclude(status="cancelled")
    if statuses:
        orders = orders.filter(status=statuses[0])
    return list(orders.order_by("id").values_list("id", flat=True))
