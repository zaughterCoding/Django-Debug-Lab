import pytest
from lab.models import Member
from . import views


@pytest.fixture
def pair():
    return Member.objects.create(email="a@x.com", balance=12), Member.objects.create(email="b@x.com")


def test_move(pair):
    a, b = pair
    views.transfer(a.id, b.id, 12)
    assert list(Member.objects.order_by("pk").values_list("balance", flat=True)) == [0, 12]


def test_outage(pair, monkeypatch):
    a, b = pair

    def offline(*args):
        raise RuntimeError("unavailable")

    monkeypatch.setattr(views, "credit", offline)
    with pytest.raises(RuntimeError):
        views.transfer(a.id, b.id, 5)
    a.refresh_from_db()
    b.refresh_from_db()
    assert (a.balance, b.balance) == (12, 0)


def test_overdraft(pair):
    with pytest.raises(ValueError):
        views.transfer(pair[0].id, pair[1].id, 13)
