from django.db.models import Q
from lab.models import Order


def find(term):
    hits = Order.objects.filter(
        Q(buyer__name__icontains=term) | Q(lines__product__name__icontains=term)
    )
    return list(hits.order_by("id").values_list("id", flat=True))
