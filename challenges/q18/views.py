from lab.models import Order


def window(start, end):
    return Order.objects.filter(day__gt=start, day__lt=end).count()
