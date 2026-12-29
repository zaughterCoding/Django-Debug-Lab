from django.db.models import Count
from lab.models import Reservation


def busy(room, start, end):
    return Reservation.objects.filter(
        room=room, cancelled=False, start__lte=end, end__gte=start
    ).exists()


def summary():
    rows = Reservation.objects.all().values("room").annotate(n=Count("id"))
    return {row["room"]: row["n"] for row in rows}
