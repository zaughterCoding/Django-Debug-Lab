import json
from django.http import JsonResponse
from lab.models import Product, Order


from .cart import add, checkout, totals, Unavailable


def endpoint(request):
    data = json.loads(request.body)
    order = Order.objects.filter(pk=data.get("order")).first()
    if not order:
        return JsonResponse({}, status=404)
    if order.status != "open":
        return JsonResponse({}, status=409)
    if data.get("checkout"):
        try:
            checkout(order)
        except Unavailable:
            return JsonResponse({}, status=409)
        return JsonResponse(totals(order))
    qty = data.get("quantity")
    if not isinstance(qty, int) or qty < 1:
        return JsonResponse({}, status=400)
    item = Product.objects.filter(pk=data.get("product")).first()
    if not item:
        return JsonResponse({}, status=404)
    created = add(order, item, qty)
    return JsonResponse(totals(order), status=201 if created else 200)
