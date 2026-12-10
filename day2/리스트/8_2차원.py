matrix = [[10, 20, 30], [40, 50, 60]]
# 첫 번째 행 전체와 두 번째 행의 세 번째 값을 꺼냅니다.
print(matrix[0])
print(matrix[1][2])

# 행을 하나씩 꺼낸 다음 각 행의 값을 출력합니다.
# for row in matrix:
#     for value in row:
#         print(value, end=" ")
#     print()

# 잘못된 초기화: 같은 행 리스트를 세 번 참조합니다.
a = [[0] * 3] * 3
a[0][0] = 1
print(a)

# 올바른 초기화: 반복마다 별도의 행 리스트를 만듭니다.
b = []
for i in range(3):
    b.append([0] * 3)
b[0][0] = 1
print(b)