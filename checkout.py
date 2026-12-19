"""Shipping fees for a small checkout, in whole Indian rupees."""

FREE_SHIPPING_MINIMUM = 500
STANDARD_FEE = 40


def shipping_fee(subtotal: int) -> int:
    """Orders of ₹500 or more ship free."""
    if subtotal < 0:
        raise ValueError("Order subtotal cannot be negative")
    if subtotal >= FREE_SHIPPING_MINIMUM:
        return 0
    return STANDARD_FEE
