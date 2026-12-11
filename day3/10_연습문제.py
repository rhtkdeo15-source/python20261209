# 1.  상품 주문 정보 처리
names = "키보드,마우스,모니터,스피커"
prices = "35000,15000,180000,25000"
quantities = "2,3,1,2"

name = names.split(",")
price = prices.split(",")
quantitie = quantities.split(",")

price_list = []
quantitie_list = []

price_list = list(map(int, price))
quantitie_list = list(map(int, quantitie))

total = []
for i, (a, b, c) in enumerate(zip(name, price_list, quantitie_list), start=1):
    num = b * c
    total.append(num)

    print(f"{i}. {a}")
    print(f"가격: {b:,}원")
    print(f"수량: {c}개")
    print(f"주문 금액: {num:,}원")
    print()
max_price = max(total)
max_index = total.index(max_price)  
max_name = name[max_index]          

print(f"전체 주문 수량: {sum(quantitie_list)}개")
print(f"총 주문 금액: {sum(total):,}원")
print(f"최고 주문 금액 상품: {max_name}")
print(f"최고 주문 금액: {max_price:,}원")