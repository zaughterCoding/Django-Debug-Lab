import json
from django.http import JsonResponse
from lab.models import Member


def endpoint(request):
    member = Member.objects.get()
    bio = json.loads(request.body).get("bio") or ""
    if not isinstance(bio, str):
        return JsonResponse({}, status=400)
    member.bio = bio.strip()
    member.save()
    return JsonResponse({"bio": member.bio})
