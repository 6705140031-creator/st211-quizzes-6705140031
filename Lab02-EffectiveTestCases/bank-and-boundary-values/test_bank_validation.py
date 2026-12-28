# Student: Min Thu Kha | Student ID: 6705140031
import pytest

from bank import BankAccount


@pytest.mark.parametrize("amount", [0, -1, -25])
def test_deposit_rejects_non_positive_amounts(amount):
    account = BankAccount(100)
    with pytest.raises(ValueError, match="positive"):
        account.deposit(amount)


@pytest.mark.parametrize("amount", [0, -1, -50])
def test_withdraw_rejects_non_positive_amounts(amount):
    account = BankAccount(100)
    with pytest.raises(ValueError, match="positive"):
        account.withdraw(amount)


def test_withdraw_rejects_amount_greater_than_balance():
    account = BankAccount(20)
    with pytest.raises(ValueError, match="Insufficient funds"):
        account.withdraw(21)


def test_negative_opening_balance_is_rejected():
    with pytest.raises(ValueError, match="Opening balance"):
        BankAccount(-1)
