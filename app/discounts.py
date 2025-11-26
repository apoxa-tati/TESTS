# discounts.py (итерация 1)
class Coupon:
    def __init__(self, kind: str, value: float = 0.0):
        self.kind = kind
        self.value = value


def apply_discount(amount: float, coupon: Coupon | None) -> float:
    if coupon is None:
        return amount
    if coupon.kind == "fixed":
        return max(0.0, round(amount - coupon.value, 2))
    if coupon.kind == "percent":
        return max(0.0, round(amount * (1 - coupon.value / 100.0), 2))
    if coupon.kind == "delivery_free":
        return amount  # просто ветка для примера
    raise ValueError("Unknown coupon kind")


amount = 100.0

apply_discount(amount, Coupon("fixed", 15))  # → 85.0
apply_discount(amount, Coupon("percent", 20))  # → 80.0
apply_discount(amount, Coupon("fixed", 150))  # → 0.0 (не уходим в минус)
apply_discount(amount, Coupon("delivery_free"))  # → 100.0
apply_discount(amount, None)  # → 100.0
