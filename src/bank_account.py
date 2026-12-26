class BankAccount:

    def __init__(self, owner: str, balance: int = 0):

        if owner is None or not owner.strip():
            raise ValueError("Владелец не может быть пустой строкой")

        if balance < 0:
            raise ValueError("Баланс не может быть отрицательным")

        self.__owner = owner
        self.__balance = balance


    def deposit(self, amount: int) -> None:

        if amount <= 0:
            raise ValueError("Сумма пополнения должна быть положительной")

        self.__balance += amount


    def withdraw(self, amount: int) -> None:

        if amount <= 0:
            raise ValueError("Сумма изъятия должна быть положительной")

        if amount > self.__balance:
            raise ValueError("Недостаточно средств")

        self.__balance -= amount


    def get_owner(self) -> str:
        return self.__owner


    def get_balance(self) -> int:
        return self.__balance
