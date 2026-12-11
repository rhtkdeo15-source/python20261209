# def temp() :
#     print("zzz")
#     temp()

# temp()

def factorial(n):
    # 음수는 이 예제에서 허용하지 않습니다.
    if n < 0:
        raise ValueError("0 이상의 정수가 필요합니다")
    # 0!과 1!은 1이므로 더 이상 호출하지 않습니다.
    if n <= 1:
        return 1
    # 더 작은 문제의 결과에 현재 숫자를 곱합니다.
    return n * factorial(n - 1)

print(factorial(5))