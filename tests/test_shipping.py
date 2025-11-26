from app.shipping import calculate_shipping
import pytest


@pytest.mark.parametrize(
    "weight, zone, expected",
    [
        (1.0, "local", 120.0),  # 100 + 20*1
        (2.0, "regional", 210.0),  # 150 + 30*2
        (3.0, "global", 650.0),  # 500 + 50*3
        (0.0, "local", 100.0),  # минимум 100
    ],
)
def test_calculate_shipping_basic(weight, zone, expected):
    assert calculate_shipping(weight, zone) == expected


def test_unknown_zone():
    with pytest.raises(ValueError):
        calculate_shipping(1.0, "moon")


def test_negative_weight():
    with pytest.raises(ValueError):
        calculate_shipping(-1.0, "local")
