def calculate_shipping(weight: float, zone: str) -> float:
    if weight < 0:
        raise ValueError("Negative weight")
    if zone == "local":
        return 100 + weight * 20
    elif zone == "regional":
        return 150 + weight * 30
    elif zone == "global":
        return 500 + weight * 50
    else:
        raise ValueError("Unknown zone")
