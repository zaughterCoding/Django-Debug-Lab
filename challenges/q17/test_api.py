import pytest
from lab.models import Order
from . import views


@pytest.mark.parametrize("states,indices", [([], [0, 1]), (["cancelled"], [2]), (["open", "sent"], [0, 1])])
def test_statuses(states, indices):
    rows = [Order.objects.create(status=s) for s in ["open", "sent", "cancelled"]]
    assert views.visible(states) == [rows[i].id for i in indices]
