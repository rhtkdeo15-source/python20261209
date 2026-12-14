class BankAccount:
    def __init__(self):
        self._temp = 0
        self.__balance = 0

    def deposit(self, amount):
        # 양수인 금액만 잔액에 더합니다.
        if amount > 0:
            self.__balance += amount
            return True
        return False

    def get_balance(self):
        return self.__balance

b = BankAccount()
# print(b._BankAccount__balance)  이렇게 하면 접근은 가능 
b = BankAccount()
print(b.deposit(10000))
print(b.deposit(-5000))
print(b.get_balance())