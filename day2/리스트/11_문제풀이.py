cart =[]
while True : 
    menu = input("1.추가 2.삭제 3.조회 4.종료")
    if menu == "1" :
        name = input("상품명 : ")
        if name in cart :
            print("이미 등록된 상품입니다")
        else :
            cart.append(name)
    elif menu == "2" : 
        name = input("삭제할 상품 : ")
        if name in cart :
            cart.remove(name)
        else :
            print("없는 상품입니다.")
    elif menu == "3" :
        print(cart)
    else : 
        break
print("최종 장바구니 :", cart)