# 입력받은 전체 숫자를 저장할 리스트
numbers = []

# 숫자의 종류에 따라 각각 저장할 리스트
positive = []
negative = []
zero = []

for i in range(7) :
    num = int(input(f"{i + 1}번째 숫자 : "))
    numbers.append(num)


    if num > 0 :
        positive.append(num)
    elif num < 0 :
        negative.append(num)
    else :
        zero.append(num)

print("=====숫자 분류 결과=====")
print("전체출력 :", numbers)

positive.sort()
negative.sort()

print("양수 :", positive)
print("양수 갯수 :", len(positive))

print("음수 :", negative)
print("음수 갯수 :", len(negative))

print("0 :", zero)
print("0 갯수 :", len(zero))