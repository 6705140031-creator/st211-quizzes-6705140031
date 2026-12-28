# Student: Min Thu Kha | Student ID: 6705140031
def calculate_shipping(weight: float, express: bool = False, international: bool = False) -> float:
    if weight <= 0:
        raise ValueError("Weight must be positive")
    cost = weight * 2
    if express:
        cost *= 1.5
    if weight > 20:
        cost += 15
    if international:
        cost += 25
    return round(cost, 2)


def free_shipping_eligible(order_total: float, member: bool = False) -> bool:
    return order_total >= 75 or (member and order_total >= 50)
