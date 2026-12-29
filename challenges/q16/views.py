from django.db.models import Q
from lab.models import Product


def search(term):
    rows = Product.objects.filter(stock__gt=0)
    matches = Q(name__icontains=term) and Q(description__icontains=term)
    return list(rows.filter(matches).order_by("id").values_list("name", flat=True))
