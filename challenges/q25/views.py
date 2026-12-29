from django.db.models import Sum, F
from lab.models import Line


def statement():
    return list(
        Line.objects.filter(order__status="paid")
        .values("product_id")
        .annotate(units=Sum("quantity"), cents=Sum(F("product__price")))
        .order_by("cents", "product_id")
    )
