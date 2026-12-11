# greet라는 이름의 함수를 만들어 둡니다.
def greet(name,age):
    # 호출될 때마다 이 문장이 실행됩니다.
    print(f"{name}님 안녕하세요!")
    if age >= 19 :
        print("성인입니다.")

greet("홍길동", 20)
greet("철수", 15)
# greet("영희")

def add(a, b):
    # 전달받은 두 수를 더한 결과를 돌려줍니다.
    return a + b

result = add(5, 10)
print(result)
print(add(3,5))