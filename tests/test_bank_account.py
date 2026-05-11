import pytest

from app.bank_account import BankAccount


@pytest.fixture
def account():
    return BankAccount("Jan", 100)


def test_create_account_with_default_balance():
    account = BankAccount("Jan")

    assert account.balance == 0.0


def test_create_account_with_initial_balance():
    account = BankAccount("Jan", 100)

    assert account.balance == 100


def test_create_account_with_negative_balance_raises():
    with pytest.raises(
        ValueError,
        match="Saldo początkowe nie może być ujemne",
    ):
        BankAccount("Jan", -10)


@pytest.mark.parametrize("amount", [50, 20, 10])
def test_deposit_increases_balance(amount):
    account = BankAccount("Jan", 100)

    account.deposit(amount)

    assert account.balance == 100 + amount


def test_deposit_negative_amount_raises(account):
    with pytest.raises(
        ValueError,
        match="Kwota wpłaty musi być dodatnia",
    ):
        account.deposit(-10)


def test_deposit_zero_raises(account):
    with pytest.raises(
        ValueError,
        match="Kwota wpłaty musi być dodatnia",
    ):
        account.deposit(0)


def test_withdraw_decreases_balance(account):
    account.withdraw(30)

    assert account.balance == 70


def test_withdraw_more_than_balance_raises(account):
    with pytest.raises(
        ValueError,
        match="Brak wystarczających środków",
    ):
        account.withdraw(200)


def test_withdraw_negative_amount_raises(account):
    with pytest.raises(
        ValueError,
        match="Kwota wypłaty musi być dodatnia",
    ):
        account.withdraw(-10)


def test_transfer_moves_money_between_accounts():
    account_a = BankAccount("Jan", 100)
    account_b = BankAccount("Anna", 0)

    account_a.transfer(account_b, 50)

    assert account_a.balance == 50
    assert account_b.balance == 50


def test_repr():
    account = BankAccount("Jan", 100)

    result = repr(account)

    assert result == "BankAccount(owner='Jan', balance=100)"
