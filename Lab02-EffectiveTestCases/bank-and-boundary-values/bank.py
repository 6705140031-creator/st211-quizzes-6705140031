# Student: Min Thu Kha | Student ID: 6705140031
class BankAccount:
    def __init__(self, balance: float = 0):
        if balance < 0:
            raise ValueError("Opening balance cannot be negative")
        self.balance = balance

    def deposit(self, amount: float) -> float:
        if amount <= 0:
            raise ValueError("Deposit amount must be positive")
        self.balance += amount
        return self.balance

    def withdraw(self, amount: float) -> float:
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive")
        if amount > self.balance:
            raise ValueError("Insufficient funds")
        self.balance -= amount
        return self.balance
