import pytest
from lab.models import Member
from . import views


@pytest.mark.parametrize("names,expected", [(["brad", "Cy"], [0, 1]), (["ann", "Ann", "ann"], [0, 1, 2])])
def test_order(names, expected):
    for i, name in enumerate(names):
        Member.objects.create(name=name, email=f"{i}@x.com")
    assert views.directory() == [f"{i}@x.com" for i in expected]
