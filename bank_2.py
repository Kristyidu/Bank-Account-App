import random

class BankAccount:
    promo_prize = 2000

    def __init__(self, name, amount, hasPromo=False, isAdmin=False, wantsEmail=False, wantsSMS=False):
     
        if hasPromo:
            amount += self.promo_prize

        self.account_name = name
        self.account_balance = amount
        self.account_number = random.randint(100, 900)
        self.isAdmin = isAdmin
        self.isFrozen = False
        self.wantsEmail = wantsEmail
        self.wantsSMS = wantsSMS

    def send_message(self, message):
        if self.wantsEmail:
            print(f"[Email message to {self.account_name}]: {message}")
        if self.wantsSMS:
            print(f"[SMS to {self.account_name}]: {message}")

    def deposit(self, amount):
        if self.isFrozen:
            return "Your account is frozen. Deposit not allowed."

        if amount > 0:
            self.account_balance += amount
            newMessage = f"Deposit of ${amount} successful. New balance: ${self.account_balance}"
            self.send_message(newMessage)
            return newMessage
        else:
            return "Deposit amount must be above 0."

    def withdraw(self, amount):
        if self.isFrozen:
            return "Your account is frozen. Withdrawal not allowed."

        if amount > self.account_balance:
            return "invalid transaction"
        else:
            self.account_balance -= amount
            newMessage = f"Withdrawal of ${amount} successful. New balance: ${self.account_balance}"
            self.send_message(newMessage)
            return "success"

    def transfer(self, recipient, amount_to_send):
        if self.isFrozen:
            return "Account is frozen. Transfer not allowed."

        if recipient.isFrozen:
            return "Recipient account is frozen. Transfer failed."

        tx = self.withdraw(amount_to_send)
        if tx == "success":
            recipient.deposit(amount_to_send)
            return "Transfer successful"
        else:
            return "Transfer failed: " + tx

    def freeze_account(self, by_account):
        if not by_account.isAdmin:
            return "Only admins can freeze accounts."
        if self.isFrozen:
            return "Account is already frozen."
        self.isFrozen = True
        return f"Your account {self.account_name} has been frozen by {by_account.account_name}."

    def unfreeze_account(self, by_account):
        if not by_account.isAdmin:
            return "Only admins can unfreeze accounts."
        if not self.isFrozen:
            return "Your account is not frozen."
        self.isFrozen = False
        return f"Your account {self.account_name} has been unfrozen by {by_account.account_name}."

admin = BankAccount("Admin", 5000, isAdmin=True)
ab = BankAccount("MrP", 10000, True, wantsEmail=True, wantsSMS=True)
jc = BankAccount("Jc", 2000, wantsSMS=True)

print("==========================")
print(f"Account: {ab.account_name}, Balance: {ab.account_balance}, Frozen: {ab.isFrozen}")
print(f"Account: {jc.account_name}, Balance: {jc.account_balance}, Frozen: {jc.isFrozen}")

print("\n========================")
ab.deposit(5000)
jc.deposit(1000)

print("\n========================")
ab.withdraw(2000)
jc.withdraw(700)

print("\n=========================")
ab.transfer(jc, 1000)

print("\n=== Freeze MrP's Account ===")
result = admin.freeze_account(ab)
print(result)

print("\n=== Deposit to Frozen account ===")
print(ab.deposit(100)) 

print("\n=== Withdaral from frozen account ===")
print(ab.withdraw(500))  

print("\n=== Transfer from frozen account ===")
print(ab.transfer(jc, 200)) 

print("\n=== Unfreeze MrP==========")
result = admin.unfreeze_account(ab)
print(result)

print("\n=== Deposit===============")
ab.deposit(300)