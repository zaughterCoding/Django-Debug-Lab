from django.http import JsonResponse
from lab.models import Member


def endpoint(request):
    email = request.POST.get("email", "").strip()
    if not email:
        return JsonResponse({}, status=400)
    person = Member.objects.create(email=email)
    return JsonResponse({"id": person.id}, status=201)
