# 일반 반복문으로 제곱 리스트를 만듭니다.
squares = []
for n in range(1, 6):
    squares.append(n ** 2)
print(squares)

# 같은 작업을 리스트 컴프리헨션으로 작성합니다.
print([n ** 2 for n in range(1, 6)])

# 조건이 참인 짝수만 새 리스트에 넣습니다.
print([n for n in range(1, 11) if n % 2 == 0])