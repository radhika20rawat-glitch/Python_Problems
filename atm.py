class Account:
    def __init__(self, name, pin, balance=0.0):
        self.name = name
        self.pin = pin
        self.balance = balance

    def deposit(self, amount):
        if not amount > 0:
            return "Amount must be positive"
        self.balance += amount
        return "Deposit successful"

    def withdraw(self, amount):
        if not amount > 0:
            return "Amount must be positive"
        if amount > self.balance:
            return "Insufficient funds"
        self.balance -= amount
        return "Withdrawal successful"
