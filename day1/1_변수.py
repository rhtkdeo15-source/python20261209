age = 20
name = "홍길동"
print(age + 5)
# print(name + 10)

user_name = "김철수"
user_age = 30
print(user_name, user_age)

print(type(user_name))
print(type(20).__name__)

print(type(True))
print(type(None))

print(10 / 2) # 정수끼리 나누기 해도 실수(float)를 반환
print(10 // 2) #정수로 반환은 //

# 따옴표 종류를 다르게 사용하면 문장 안에 따옴표를 넣을 수 있습니다.
print("I'm a student")

# 세 개의 따옴표는 여러 줄 문자열을 만들 수 있습니다.
message = """
안녕하세요
파이썬
재밌다?
ㅋㅋㅋ
"""

print(message)

# 파이썬에는 문자열을 곱할수있다 예)"안녕 " * 3 = 안녕 안녕 안녕
print("*" * 20)

# len()은 문자열 길이를 보여준다
print(len(message))

print(message[4])

name = "홍길동"
age = 20
# f를 붙이고 중괄호 안에 변수를 넣으면 값이 들어갑니다.
print(f"제 이름은 {name}이고 나이는 {age}살입니다.")
print(f"내년에는 {age + 1}살입니다.")

is_login = True
is_admin = False
print(is_login, is_admin)
# 비교 결과도 bool입니다.
print(20 > 18)
print(10 == 20)
print(type(is_login))

# None은 아직 값이 없거나 결과가 없음을 나타내는 특별한 객체입니다. 변수 자체가 만들어지지 않은 상태와는 다릅니다.
# 아직 전화번호를 입력하지 않았습니다.
phone = None
print(phone)
print(type(phone))
# None인지 확인할 때는 is None을 사용합니다.
print(phone is None)
phone = "010-1234-5678"
print(phone is None)

# 파이썬은 동적 타이핑 언어입니다. 변수 이름에 자료형이 고정되지 않고, 실행 중 가리키는 객체의 자료형이 달라질 수 있습니다.
value = 100
print(value, type(value))
value = "백"
print(value, type(value))
value = True
print(value, type(value))

# print("가격: " + 5000) # 문자열 + 숫자 파이썬에서는 오류
print("가격: " + str(5000)) # 숫자를 문자열로 변환하면 가능

# input()은 숫자를 입력해도 문자열을 반환합니다. # input은 자바에 스케너
age_text = input("나이를 입력하세요: ")
age = int(age_text)
print(f"내년 나이: {age + 1}")