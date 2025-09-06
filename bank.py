import random
class BankAccount:
    promo_prize = 2000
    def __init__(self, name, amount, hasPromo = False): 
        if hasPromo:
            amount += self.promo_prize

        self.account_name = name
        self.account_balance = amount
        self.account_number = random.randint(100, 900)

    def deposit(self, amount):
        if amount > 0:
            self.account_balance += amount
        else:
            return f"Deposit amount must be positive."

    def withdraw(self, amount):
        if amount > self.account_balance:
            return "invalid transaction"
        else:
            self.account_balance -= amount
            return "success"


    def transfer(self, recipient, amount_to_send):
        tx =  self.withdraw(amount_to_send)
        if tx == "success":
            recipient.deposit(amount_to_send)    

ab = BankAccount("MrP", 10000, True)
jc = BankAccount("Jc", 2000)
#wallex = BankAccount("Wallex", 4000, )
print("initial ransaction")
print(f"Account: {ab.account_name}, Balance: {ab.account_balance}, Number: {ab.account_number}")
print(f"Account: {jc.account_name}, Balance: {jc.account_balance}, Number: {jc.account_number}")

ab.deposit(5000)
jc.deposit(1000)
print("tansaction after deposit")
print(f"Account: {ab.account_name}, Balance: {ab.account_balance}, Number: {ab.account_number}")
print(f"Account: {jc.account_name}, Balance: {jc.account_balance}, Number: {jc.account_number}")

ab.withdraw(2000)
jc.withdraw(700)

print("tansaction after withdrawal")
print(f"Account: {ab.account_name}, Balance: {ab.account_balance}, Number: {ab.account_number}")
print(f"Account: {jc.account_name}, Balance: {jc.account_balance}, Number: {jc.account_number}")

ab.transfer(jc, 1000)
#jc.transfer(ab, 2000)

print("tansaction after transfer")
print(f"Account: {ab.account_name}, Balance: {ab.account_balance}, Number: {ab.account_number}")
print(f"Account: {jc.account_name}, Balance: {jc.account_balance}, Number: {jc.account_number}")