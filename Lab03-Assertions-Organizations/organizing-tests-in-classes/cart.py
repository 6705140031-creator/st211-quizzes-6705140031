# Student: Min Thu Kha | Student ID: 6705140031
class ShoppingCart:
    def __init__(self):
        self.items: list[tuple[str, float]] = []

    def add(self, name: str, price: float) -> None:
        if not name:
            raise ValueError("Item name is required")
        if price < 0:
            raise ValueError("Price cannot be negative")
        self.items.append((name, price))

    def count(self) -> int:
        return len(self.items)

    def total(self) -> float:
        return sum(price for _, price in self.items)
