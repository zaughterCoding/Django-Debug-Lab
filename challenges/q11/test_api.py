from lab.models import Member
from . import views


def test_saved():
    pk = views.enroll(" Kai ", "k@example.org")
    assert pk is not None
    assert Member.objects.get(pk=pk).name == "Kai"


def test_same_name():
    assert views.enroll("Kai", "a@x.com") != views.enroll("Kai", "b@x.com")
