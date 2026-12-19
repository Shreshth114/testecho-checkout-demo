import pytest
from checkout import shipping_fee


def test_standard_fee_below_threshold() -> None:
    assert shipping_fee(499) == 40


def test_free_shipping_at_threshold() -> None:
    assert shipping_fee(500) == 0, "Orders of exactly ₹500 should ship free"


def test_free_shipping_above_threshold() -> None:
    assert shipping_fee(501) == 0


def test_negative_subtotal_is_rejected() -> None:
    with pytest.raises(ValueError, match="cannot be negative"):
        shipping_fee(-1)
