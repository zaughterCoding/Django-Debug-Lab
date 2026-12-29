import pytest
from . import views


@pytest.mark.parametrize("subtotal,damaged,net", [(5, False, 4), (25, False, 22), (26, False, 23), (14, False, 13), (25, True, 25), (0, False, 0)])
def test_receipt(subtotal, damaged, net):
    assert views.refund(subtotal, damaged) == net
