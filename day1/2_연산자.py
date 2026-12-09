score = 85
# 두 비교 조건을 and로 연결합니다.
print(score >= 0 and score <= 100)
# 파이썬의 연속 비교 문법입니다.
print(0 <= score <= 100)
print(0 <= 120 <= 100)

# 어떤 값이 문자열이나 리스트 같은 데이터 모음에 들어 있는지 확인합니다. in : 포함O, not in : 포함X
message = "Hello Python"
# 문자열 안에 해당 글자들이 연속해서 들어 있는지 확인합니다.
print("Python" in message)
print("python" in message)
print("Java" not in message)
# 여러 이름을 모아 둔 리스트입니다.
users = ["홍길동", "김철수", "이영희"]
print("김철수" in users)
print("박민수" not in users)

# 내용은 같지만 별도로 만든 두 리스트입니다.
a = [1, 2]
b = [1, 2]
z = [2, 1]
# c는 a가 가리키는 바로 그 리스트를 가리킵니다.
c = a
print(a == b)
print(a == z)
print(a is b)
print(a is c)