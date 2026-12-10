import copy
# a = [10, 20]
# b = a.copy()
# print(a == b)
# print(a in b)
# b[0] = 99
# print(a, b)

original = [10, 20, [1, 2], [3, 4]]
# 얕은 복사: 내부 리스트는 공유합니다.
shallow = original.copy()
print(shallow)
shallow[0] = 99
shallow[2][0] = 88
print(original)

# 깊은 복사: 내부 리스트도 독립적으로 복사합니다.
deep = copy.deepcopy(original)
deep[2][1] = 77
print(original)