import pytest

from src.bank_account import BankAccount


def test_create_account():
    account = BankAccount("Plyusha", 2000)

    assert account.get_owner() == "Plyusha"
    assert account.get_balance() == 2000


def test_create_account_with_default_balance():
    account = BankAccount("Valera")

    assert account.get_balance() == 0


@pytest.mark.parametrize(
    "balance",
    [0, 1, 1000, 1_000_000]
)
def test_create_account_with_valid_balance(balance):
    account = BankAccount("Boris", balance)

    assert account.get_balance() == balance


@pytest.mark.parametrize(
    "owner",
    [None, "", " ", "   ", "\t", "\n"]
)
def test_create_account_with_invalid_owner(owner):
    with pytest.raises(ValueError) as exception:
        BankAccount(owner, 1000)

    assert str(exception.value) == "Владелец не может быть пустой строкой"


@pytest.mark.parametrize(
    "balance",
    [-1, -25_000, -1_000_000]
)
def test_create_account_with_negative_balance(balance):
    with pytest.raises(ValueError) as exception:
        BankAccount("Vadim", balance)

    assert str(exception.value) == "Баланс не может быть отрицательным"


def test_deposit(account):
    account_balance = account.get_balance()
    deposit_sum = 500
    account_after_deposit = account_balance + deposit_sum

    account.deposit(deposit_sum)

    assert account.get_balance() == account_after_deposit


@pytest.mark.parametrize(
    "initial_balance, amount, expected_balance",
    [
        (1000, 500, 1500),
        (0, 500, 500),
        (1000, 1, 1001),
        (1000, 1000, 2000),
        (1000, 1_000_000, 1_001_000)
    ]
)
def test_deposit_with_valid_amount(
    initial_balance,
    amount,
    expected_balance
):
    account = BankAccount("Vadim", initial_balance)

    account.deposit(amount)

    assert account.get_balance() == expected_balance


@pytest.mark.parametrize(
    "amount",
    [0, -1, -100, -1000, -1_000_000]
)
def test_deposit_with_invalid_amount(account, amount):
    account_balance = account.get_balance()

    with pytest.raises(ValueError) as exception:
        account.deposit(amount)

    assert str(exception.value) == (
        "Сумма пополнения должна быть положительной"
    )

    assert account.get_balance() == account_balance


def test_withdraw(account):
    account_balance = account.get_balance()
    withdraw_sum = 300
    account_balance_after_withdraw = account_balance - withdraw_sum
    account.withdraw(withdraw_sum)

    assert account.get_balance() == account_balance_after_withdraw


@pytest.mark.parametrize(
    "initial_balance, amount, expected_balance",
    [
        (1000, 300, 700),
        (1000, 1, 999),
        (1000, 999, 1),
        (1000, 1000, 0),
        (5000, 2000, 3000),
        (1, 1, 0)
    ]
)
def test_withdraw_with_valid_amount(
    initial_balance,
    amount,
    expected_balance
):
    account = BankAccount("Vadim", initial_balance)

    account.withdraw(amount)

    assert account.get_balance() == expected_balance


def test_withdraw_entire_balance(account):
    account_balance = account.get_balance()

    account.withdraw(account_balance)

    assert account.get_balance() == 0


@pytest.mark.parametrize(
    "amount",
    [0, -1, -100, -1000, -1_000_000]
)
def test_withdraw_with_invalid_amount(account, amount):
    account_balance = account.get_balance()

    with pytest.raises(ValueError) as exception:
        account.withdraw(amount)

    assert str(exception.value) == (
        "Сумма изъятия должна быть положительной"
    )

    assert account.get_balance() == account_balance


@pytest.mark.parametrize(
    "initial_balance, amount",
    [
        (1000, 1001),
        (1000, 5000),
        (1000, 1_000_000),
        (0, 1),
        (1, 2)
    ]
)
def test_withdraw_with_insufficient_funds(
    initial_balance,
    amount
):
    account = BankAccount("Vadim", initial_balance)

    with pytest.raises(ValueError) as exception:
        account.withdraw(amount)

    assert str(exception.value) == "Недостаточно средств"

    assert account.get_balance() == initial_balance