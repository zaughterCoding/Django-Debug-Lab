import json
from django.http import JsonResponse
from datetime import datetime
from lab.models import Member, Reservation


from .schedule import busy, summary


def endpoint(request):
    if request.method == "GET":
        return JsonResponse({"rooms": summary()})
    actor = request.headers.get("X-Member", "")
    if not actor.isdigit() or not Member.objects.filter(pk=actor).exists():
        return JsonResponse({}, status=401)
    data = json.loads(request.body)
    if request.method == "PATCH":
        booking = Reservation.objects.filter(pk=data.get("id")).first()
        if not booking:
            return JsonResponse({}, status=404)
        if booking.owner_id != actor:
            return JsonResponse({}, status=403)
        if booking.cancelled:
            return JsonResponse({}, status=409)
        booking.cancelled = True
        booking.save()
        return JsonResponse({"id": booking.pk})
    try:
        start, end = [datetime.fromisoformat(data[key]) for key in ("start", "end")]
    except (KeyError, ValueError, TypeError):
        return JsonResponse({}, status=400)
    if start.tzinfo is None or end.tzinfo is None or start >= end:
        return JsonResponse({}, status=400)
    if busy(data["room"], start, end):
        return JsonResponse({}, status=409)
    booking = Reservation.objects.create(owner_id=actor, room=data["room"], start=start, end=end)
    return JsonResponse({"id": booking.pk}, status=201)
