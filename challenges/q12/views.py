from django.http import JsonResponse
from lab.models import Member


def endpoint(request, pk):
    member = Member.objects.get(pk=pk)
    if member is None:
        return JsonResponse({"error": "unknown member"}, status=404)
    return JsonResponse({"name": member.name})
