import pytest

from src.bank_account import BankAccount


@pytest.fixture
def account():
    return BankAccount("Vadim", 1000)
