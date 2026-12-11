def calculate_order(name, *prices):
    # 1. 주문 개수 및 총 주문 금액 계산
    count = len(prices)
    total = sum(prices)
    
    # 2. 총 주문 금액에 따른 할인율 적용
    if total >= 50000:
        discount_rate = 0.10
    elif total >= 30000:
        discount_rate = 0.05
    else:
        discount_rate = 0
        
    # 3. 할인 금액 및 최종 결제 금액 계산 (소수점 제거를 위해 int 변환)
    discount = int(total * discount_rate)
    final_price = total - discount
    
    # 4. 결과 출력 (천 단위 쉼표 적용)
    print(f"손님 이름: {name}")
    print(f"주문 개수: {count}개")
    print(f"총 주문 금액: {total:,}원")
    print(f"할인 금액: {discount:,.0f}원")
    print(f"최종 결제 금액: {final_price:,.0f}원\n")


# ===== 프로그램 실행 =====
print("===== 주문 내역 =====\n")

calculate_order("민수", 8000, 12000)
calculate_order("지영", 15000, 9000, 18000)
calculate_order("수빈", 7000)
calculate_order("현우", 12000, 15000, 8000, 20000)
