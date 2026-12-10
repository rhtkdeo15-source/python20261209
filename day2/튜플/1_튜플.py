# x 좌표와 y 좌표를 하나의 묶음으로 저장합니다.
point = (10, 20)
print(point)
print(point[0])  # 첫 번째 좌표
print(point[-1]) # 마지막 좌표
print(len(point)) # 항목 개수

# point[0] = 99 # 수정 불가능

num = (100,)
print(type(num))
num2 = 100, 200
print(type(num2))
# 구분을 위해서 ()를 사용 빈 튜플은 그냥 ()괄호 한개짜리는 ,가있어야 함