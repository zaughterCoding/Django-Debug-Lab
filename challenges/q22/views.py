from lab.models import Order


def receipts(member):
    rows = member.orders.all()
    rows = Order.objects.filter(status="paid")
    return list(rows.order_by("-id").values_list("pk", flat=True))
