class Account:
    def __init__(self, number, owner, balance=0):
        if balance < 0:
            raise ValueError("начальный остаток не может быть отрицательным")
        self.number = number
        self.owner = owner
        self._balance = balance

    @property
    def balance(self):
        return self._balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("сумма пополнения должна быть положительной")
        self._balance += amount

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("сумма снятия должна быть положительной")
        if amount > self._balance:
            raise ValueError("недостаточно средств")
        self._balance -= amount

    def __repr__(self):
        return f"Account({self.number!r}, {self.owner!r}, {self._balance})"
