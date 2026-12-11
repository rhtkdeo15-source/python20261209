# message = "함수 밖"

# def show():
#     message = "함수 안"  # 별도의 지역변수를 만듭니다.
#     print("함수 : ", message)

# show()
# print("밖 : ", message)

# tax_rate = 0.1

# def tax(price):
#     # 함수 밖의 값을 읽어서 계산합니다.
#     return price * tax_rate
# print(tax(1000))
# count = 0

# def increase():
#     # 밖에 있는 전역변수에도 영향을 끼친다 전역변수의 의존성을 가져서 유용하게 사용하기 어렵다.
#     global count
#     count += 1

# increase()
# print(count)

# def outer():
#     count = 0
#     def inner():
#         # 내부에서 쓰이는 global이라 생각하면 됨
#         nonlocal count
#         count += 1
#     inner()
#     inner()
#     return count

# print(outer())

def add_item(items):
    items.append("포도")  # 기존 리스트 자체를 변경합니다.

fruits = ["사과"]
add_item(fruits)
print(fruits)