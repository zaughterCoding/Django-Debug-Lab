from rest_framework import serializers
from rest_framework.decorators import api_view
from rest_framework.response import Response
from lab.models import Member


class Profile(serializers.ModelSerializer):
    class Meta:
        model = Member
        fields = ["id", "name", "email", "bio"]


@api_view(["PATCH"])
def endpoint(request, pk):
    member = Member.objects.filter(pk=pk).first()
    if member is None:
        return Response({}, status=404)
    form = Profile(data=request.data)
    form.is_valid(raise_exception=True)
    form.save()
    return Response(form.data)
