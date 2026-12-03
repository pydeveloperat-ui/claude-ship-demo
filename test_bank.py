import unittest
from bank import BankAccount

class TestBankAccount(unittest.TestCase):

    def setUp(self):
        self.account = BankAccount()

    def test_deposit(self):
        self.account.deposit(1000)
        self.assertEqual(self.account.get_balance(), 1000)
  
    def test_withdraw(self):
        self.account.deposit(1000)
        self.account.withdraw(500)
        self.assertEqual(self.account.get_balance(), 500)


    def test_insuficient_balance(self):
        with self.assertRaises(ValueError):
            self.account.withdraw(500)
   
    def test_negative_deposit(self):
        with self.assertRaises(ValueError):
            self.account.deposit(-100)
   
    def test_negative_withdrawal(self):
        with self.assertRaises(ValueError):
            self.account.withdraw(-500)
   
if __name__ == "__main__":
    unittest.main()
    

   
   

	
