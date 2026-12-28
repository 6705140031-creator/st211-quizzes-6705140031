# Student: Min Thu Kha | Student ID: 6705140031
from bank import BankAccount


def test_deposit_increases_balance():
    account = BankAccount(120)
    result = account.deposit(30)
    assert result == 150
    assert account.balance == 150


def test_withdraw_decreases_balance():
    account = BankAccount(120)
    result = account.withdraw(45)
    assert result == 75
    assert account.balance == 75


def test_new_account_starts_with_zero_by_default():
    account = BankAccount()
    assert account.balance == 0
