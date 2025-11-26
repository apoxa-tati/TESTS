from app.math_utils import is_even
import pytest


@pytest.mark.parametrize(
    "n, expected",
    [
        (0, True),
        (2, True),
        (3, False),
        (101, False),
    ],
)
def test_is_even(n, expected):
    assert is_even(n) == expected
