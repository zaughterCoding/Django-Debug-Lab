from lab.models import Member


def enroll(name, email):
    member = Member(name=name.strip(), email=email)
    return member.pk
