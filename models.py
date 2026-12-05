class Transaction:
    def __init__(self, date, category, amount):
        self.date = date
        self.category = category
        self.amount = amount

class Expense(Transaction):
    def show(self):
        print(f"Expense: {self.category} - Rs. {self.amount:.2f}")

class Income(Transaction):
    def show(self):
        print(f"Income: {self.category} - Rs. {self.amount:.2f}")
