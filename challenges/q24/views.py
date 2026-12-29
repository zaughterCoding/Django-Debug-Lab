from django.db.models import Sum, Count
from lab.models import Line


def sales():
    paid = Line.objects.filter(order__status="paid")
    return paid.aggregate(lines=Count("id"), units=Count("quantity"))
