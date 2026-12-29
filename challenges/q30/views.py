from django.db import transaction
from lab.models import Member


def credit(member, amount):
    member.balance += amount
    member.save()


def transfer(source_id, target_id, amount):
    source = Member.objects.get(pk=source_id)
    target = Member.objects.get(pk=target_id)
    if amount <= 0 or source.balance < amount:
        raise ValueError("invalid amount")
    source.balance -= amount
    source.save()
    credit(target, amount)
