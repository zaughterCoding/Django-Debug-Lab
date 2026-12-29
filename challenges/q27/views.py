from rest_framework import serializers
from rest_framework.decorators import api_view
from rest_framework.response import Response
from lab.models import Member


class Profile(serializers.ModelSerializer):
    class Meta:
        model = Member
        fields = ["id", "name", "email", "bio"]


@api_view(["POST"])
def endpoint(request):
    form = Profile(data=request.data)
    if not form.is_valid():
        return Response(form.validated_data, status=400)
    return Response(form.validated_data, status=201)
