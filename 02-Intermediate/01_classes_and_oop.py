"""Classes, instance/class attributes, encapsulation conventions, and __str__."""


class BankAccount:
    bank_name = "Python National Bank"

    def __init__(self, owner: str, balance: float = 0.0) -> None:
        self.owner = owner
        self._balance = balance

    def deposit(self, amount: float) -> None:
        if amount > 0:
            self._balance += amount
            print(f"Deposited Rs {amount}. New balance: Rs {self._balance}")

    def withdraw(self, amount: float) -> None:
        if 0 < amount <= self._balance:
            self._balance -= amount
            print(f"Withdrew Rs {amount}. Remaining: Rs {self._balance}")
        else:
            print("Insufficient balance or invalid amount.")

    def __str__(self) -> str:
        return f"{self.owner}'s Account ({self.bank_name}) -> Balance: Rs {self._balance}"


if __name__ == "__main__":
    account = BankAccount("Farhan", 1000.0)
    print(account)
    account.deposit(500)
    account.withdraw(300)
    account.withdraw(5000)