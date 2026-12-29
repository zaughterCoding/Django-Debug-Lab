from rest_framework import serializers
from rest_framework.decorators import api_view
from rest_framework.response import Response


class Review(serializers.Serializer):
    rating = serializers.IntegerField(min_value=1, max_value=5)
    text = serializers.CharField()


@api_view(["POST"])
def endpoint(request):
    review = Review(request.POST)
    if not review.is_valid():
        return Response(review.errors, status=400)
    return Response(review.validated_data, status=201)
