import datetime


class ATMAccount:
    """Represents an ATM account with built-in transaction tracking."""

    def __init__(self, card_number, pin, balance=0.0):
        self.card_number = card_number
        self.pin = pin
        self.balance = float(balance)
        self.transactions = []

    def _log_transaction(self, transaction_type, amount, description):
        self.transactions.append(
            {
                "timestamp": datetime.datetime.now(),
                "type": transaction_type,
                "amount": float(amount),
                "description": description,
            }
        )

    def deposit(self, amount, description="Cash deposit"):
        if amount <= 0:
            print("Invalid deposit amount.")
            return
        self.balance += amount
        print(f"Deposited: ${amount:.2f}")
        self._log_transaction("Deposit", amount, description)

    def withdraw(self, amount, description="ATM withdrawal"):
        if amount <= 0:
            print("Invalid withdrawal amount.")
            return
        if amount > self.balance:
            print("Insufficient balance.")
            return
        self.balance -= amount
        print(f"Withdrawn: ${amount:.2f}")
        self._log_transaction("Withdrawal", amount, description)

    def check_balance(self):
        print(f"Current Balance: ${self.balance:.2f}")

    def display_transaction_history(self):
        print(f"\nTransaction History for Card: {self.card_number}")
        print("-" * 50)
        if not self.transactions:
            print("No transactions found.")
            return
        for tx in self.transactions:
            print(
                f"[{tx['timestamp']}] {tx['type']}: ${tx['amount']:.2f} ({tx['description']})"
            )




