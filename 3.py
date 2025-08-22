# Define the BankAccount class
class BankAccount:
    # Constructor to initialize account details
    def __init__(self, account_holder, account_number, balance):
        self.account_holder = account_holder
        self.account_number = account_number
        self.balance = balance

    # Method to deposit money
    def deposit(self, amount):
        self.balance += amount
        print(f"Deposited Rs.{amount}. New balance: Rs.{self.balance}")

    # Method to withdraw money
    def withdraw(self, amount):
        if amount > self.balance:
            print("Insufficient balance!")
        else:
            self.balance -= amount
            print(f"Withdrawn Rs.{amount}. New balance: Rs.{self.balance}")

    # Method to show current balance
    def show_balance(self):
        print(f"Current balance: Rs.{self.balance}")


# --- Demonstration ---
# Create a BankAccount object
account = BankAccount("Alice", "ACC123", 1000)

# Deposit money
account.deposit(500)

# Withdraw money
account.withdraw(300)

# Show balance
account.show_balance()
