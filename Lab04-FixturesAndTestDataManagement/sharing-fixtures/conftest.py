# Student: Min Thu Kha | Student ID: 6705140031
import pytest

from bank import BankAccount


@pytest.fixture
def empty_account():
    return BankAccount(0)


@pytest.fixture
def funded_account():
    return BankAccount(500)


@pytest.fixture
def sample_products():
    return [
        {"sku": "A1", "name": "Notebook", "price": 45},
        {"sku": "B2", "name": "Pen", "price": 12},
    ]
