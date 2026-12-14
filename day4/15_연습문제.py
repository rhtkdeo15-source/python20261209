class Beverage :
    def __init__(self, name, price, stock) :
        self.name = name
        self.price = price
        self.stock = stock
        self.sold_count = 0
    def sell(self, amount=1) :
        if amount > self.stock:
            print(f"{self.name} : 재고 부족")
            return
        else :
            self.stock -= amount
            self.sold_count += amount
            total_price = self.price * amount
            print(f"{self.name} {amount}잔 판매: {total_price:,}원")
    def get_sales(self) :
        return self.price * self.sold_count
    def show_info(self) :
        print(f"음료 이름: {self.name}")
        print(f"가격: {self.price:,}원")
        print(f"남은 재고: {self.stock}잔")
        print(f"누적 판매 수량: {self.sold_count}잔")
        print(f"누적 판매 금액: {self.get_sales():,}원")
        print()

coffee = Beverage("아메리카노", 3000, 10)
latte = Beverage("카페라떼", 4500, 5)
tea = Beverage("아이스티", 3500, 8)

beverages = [coffee, latte, tea]

print("===== 음료 판매 내역 =====")

coffee.sell(3)
latte.sell(2)
tea.sell(4)
latte.sell(5)
coffee.sell(2)
tea.sell()
print()
print("===== 음료별 판매 현황 =====")
print()
total_sold = 0
total_sales = 0

for beverage in beverages:
    beverage.show_info()
    total_sold += beverage.sold_count
    total_sales += beverage.get_sales()
    
print("===== 전체 판매 결과 =====\n")
print(f"전체 판매 수량: {total_sold}잔")
print(f"전체 매출: {total_sales:,}원")