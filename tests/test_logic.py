from app.validators import is_valid_age
import pytest


# Проверяем корректные значения
@pytest.mark.parametrize("age", [1, 25, 50, 119])
def test_is_valid_age_true(age):
    assert is_valid_age(age) is True  # Должно быть True


# Проверяем некорректные значения
@pytest.mark.parametrize("age", [0, -1, -50, 120, 121, 999])
def test_is_valid_age_false(age):
    assert is_valid_age(age) is False  # Должно быть False
