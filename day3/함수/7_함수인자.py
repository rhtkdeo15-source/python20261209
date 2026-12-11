def double(n):
    return n * 2

def plus(n) :
    return n + 1

def apply(func, value):
    # 전달받은 함수를 value에 적용합니다.
    return func(value)

result1 = apply(double, 10)
result2 = apply(plus, 10)