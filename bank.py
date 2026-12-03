class BankAccount:

	def __init__(self):
		self.balance = 0

	def deposit(self, amount):
		if amount <= 0:
			raise ValueError("Invalid depost")

		self.balance += amount

	def withdraw(self, amount):
		if amount <= 0:
			raise ValueError("Invalid withdrawal")

		if amount > self.balance:
			raise ValueError("Insufficient balance")

		self.balance -= amount

	def get_balance(self):
		return self.balance


