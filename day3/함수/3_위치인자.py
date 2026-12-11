# 위치, 키워드 인자

def profile(name, age):
    print(f"{name}: {age}세")

profile("홍길동", 30)
profile(age=25, name="김철수")
# profile(age=25, "박영희")
print()
def greet(name, message="안녕하세요"):
    print(f"{name}님, {message}!")

greet("김철수")
greet("홍길동", "ㅋㅋㅋㅋㅋㅋㅋㅋ")