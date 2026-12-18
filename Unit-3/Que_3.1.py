# Multi-Account Banking Application

class BankAccount:

    # Class Variables
    total_accounts = 0
    interest_rate = 5.0

    def __init__(self, account_number, name, balance=0):

        # Static Method Validation
        if not self.validate_account_number(account_number):
            raise ValueError("Invalid Account Number!")

        if balance < 0:
            raise ValueError("Balance cannot be negative!")

        # Protected Account Number
        self._account_number = account_number

        # Public Name
        self.name = name

        # Private Balance
        self.__balance = balance

        # Transaction History
        self.transaction_history = []

        BankAccount.total_accounts += 1

        self.transaction_history.append(
            f"Account created with balance Rs.{balance}"
        )

    # Deposit Method
    def deposit(self, amount):

        if amount <= 0:
            print("Enter a valid amount!")
            return

        self.__balance += amount

        self.transaction_history.append(
            f"Deposited Rs.{amount}"
        )

        print("Deposit Successful!")

    # Withdraw Method with Overdraft Protection
    def withdraw(self, amount):

        if amount <= 0:
            print("Enter a valid amount!")

        elif amount > self.__balance:
            print("Insufficient Balance! Overdraft not allowed.")

        else:
            self.__balance -= amount

            self.transaction_history.append(
                f"Withdrawn Rs.{amount}"
            )

            print("Withdrawal Successful!")

    # Transfer Method
    def transfer(self, receiver, amount):

        if not isinstance(receiver, BankAccount):
            print("Invalid receiver account!")
            return

        if receiver == self:
            print("Cannot transfer to the same account!")
            return

        if amount <= 0:
            print("Enter a valid amount!")
            return

        if amount > self.__balance:
            print("Insufficient Balance!")
            return

        self.__balance -= amount
        receiver.__balance += amount

        self.transaction_history.append(
            f"Transferred Rs.{amount} to {receiver._account_number}"
        )

        receiver.transaction_history.append(
            f"Received Rs.{amount} from {self._account_number}"
        )

        print("Transfer Successful!")

    # Check Balance
    def check_balance(self):

        print("Account Holder:", self.name)
        print("Account Number:", self._account_number)
        print("Available Balance: Rs.", self.__balance)

    # Calculate Interest
    def calculate_interest(self):

        interest = self.__balance * BankAccount.interest_rate / 100

        print("Annual Interest: Rs.", interest)

    # Transaction History
    def show_transactions(self):

        print("\n===== TRANSACTION HISTORY =====")

        for transaction in self.transaction_history:
            print(transaction)

    # Class Method
    @classmethod
    def update_interest_rate(cls, rate):

        if rate < 0:
            print("Interest rate cannot be negative!")
            return

        cls.interest_rate = rate

        print("Interest Rate Updated Successfully!")

    # Static Method
    @staticmethod
    def validate_account_number(account_number):

        return (
            account_number.isdigit()
            and len(account_number) == 10
        )


# Main Banking Application

accounts = {}

while True:

    print("\n================================")
    print("   MULTI-ACCOUNT BANKING SYSTEM")
    print("================================")

    print("1. Create Account")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Transfer Money")
    print("5. Check Balance")
    print("6. View Transaction History")
    print("7. Calculate Interest")
    print("8. Update Interest Rate")
    print("9. View Total Accounts")
    print("10. View All Accounts")
    print("11. Exit")

    try:
        choice = int(input("Enter your choice: "))

    except ValueError:
        print("Please enter a valid number!")
        continue

    # Create Account
    if choice == 1:

        account_number = input("Enter 10-digit Account Number: ")

        if account_number in accounts:
            print("Account already exists!")
            continue

        if not BankAccount.validate_account_number(account_number):
            print("Invalid Account Number!")
            continue

        name = input("Enter Account Holder Name: ")

        try:
            balance = float(input("Enter Initial Balance: "))

            account = BankAccount(
                account_number, name, balance
            )

            accounts[account_number] = account

            print("Account Created Successfully!")

        except ValueError as e:
            print("Error:", e)

    # Deposit
    elif choice == 2:

        number = input("Enter Account Number: ")

        if number in accounts:

            try:
                amount = float(input("Enter Deposit Amount: "))

                accounts[number].deposit(amount)

            except ValueError:
                print("Invalid amount!")

        else:
            print("Account Not Found!")

    # Withdraw
    elif choice == 3:

        number = input("Enter Account Number: ")

        if number in accounts:

            try:
                amount = float(input("Enter Withdrawal Amount: "))

                accounts[number].withdraw(amount)

            except ValueError:
                print("Invalid amount!")

        else:
            print("Account Not Found!")

    # Transfer
    elif choice == 4:

        sender = input("Enter Sender Account Number: ")
        receiver = input("Enter Receiver Account Number: ")

        if sender in accounts and receiver in accounts:

            try:
                amount = float(input("Enter Transfer Amount: "))

                accounts[sender].transfer(
                    accounts[receiver], amount
                )

            except ValueError:
                print("Invalid amount!")

        else:
            print("Sender or Receiver Account Not Found!")

    # Check Balance
    elif choice == 5:

        number = input("Enter Account Number: ")

        if number in accounts:
            accounts[number].check_balance()

        else:
            print("Account Not Found!")

    # Transaction History
    elif choice == 6:

        number = input("Enter Account Number: ")

        if number in accounts:
            accounts[number].show_transactions()

        else:
            print("Account Not Found!")

    # Calculate Interest
    elif choice == 7:

        number = input("Enter Account Number: ")

        if number in accounts:
            accounts[number].calculate_interest()

        else:
            print("Account Not Found!")

    # Update Interest Rate
    elif choice == 8:

        try:
            rate = float(input("Enter New Interest Rate: "))

            BankAccount.update_interest_rate(rate)

        except ValueError:
            print("Invalid interest rate!")

    # Total Accounts
    elif choice == 9:

        print("Total Bank Accounts:", BankAccount.total_accounts)

    # View All Accounts
    elif choice == 10:

        print("\n===== ALL BANK ACCOUNTS =====")

        if not accounts:
            print("No accounts available!")

        else:
            for number, account in accounts.items():

                print(
                    "Account:", number,
                    "| Name:", account.name
                )

    # Exit
    elif choice == 11:

        print("Thank you for using Banking Application!")
        break

    else:

        print("Invalid Choice!")