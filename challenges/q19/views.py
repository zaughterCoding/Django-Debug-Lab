from django.db.models.functions import Lower
from lab.models import Member


def directory():
    return list(Member.objects.order_by("name", "-id").values_list("email", flat=True))
