# numbers = [10, 20, 30, 40, 50]
# # 인덱스 1, 2, 3을 가져옵니다. 4번은 제외합니다.
# print(numbers[1:4])
# print(numbers[:3])
# print(numbers[2:])
# # 처음부터 끝까지 두 칸씩 이동합니다.
# print(numbers[::2])
# # 뒤에서 앞으로 한 칸씩 이동합니다.
# print(numbers[::-1])
# print(numbers[1:100])
# print(numbers)

# numbers = [10, 20, 30, 40, 50]

# copy1 = numbers
# copy1[0] = 99
# print(numbers)

# copy2 = numbers[:]
# copy2[1] = 88
# print(numbers)
# print(copy2)

scores = [80, 90, 70]
# 처음 두 칸을 새로운 값으로 교체합니다.
scores[:2] = [85, 100]
print(scores)