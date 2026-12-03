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

	def transfer(self, target_account, amount):

		if target_account is self:
			raise ValueError("Cannot transfer to same account")

		if not isinstance(target_account, BankAccount):
			raise TypeError("target_account must be a BankAccount")

		self.withdraw(amount)
		target_account.deposit(amount)

	def get_balance(self):
		return self.balance


