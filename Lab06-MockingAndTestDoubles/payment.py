# Student: Min Thu Kha | Student ID: 6705140031
class OrderProcessor:
    """Business logic that receives its payment gateway as a dependency."""

    def __init__(self, gateway):
        self.gateway = gateway

    def process(self, amount):
        if amount <= 0:
            raise ValueError("Payment amount must be positive")
        transaction_id = self.gateway.charge(amount)
        return f"Processed:{transaction_id}"
