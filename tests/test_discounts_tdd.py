# file: test_discounts_tdd.py
from app.discounts import apply_discount


def test_no_coupon_no_change():
    assert apply_discount(100.0, None) == 100.0  # Red сначала
