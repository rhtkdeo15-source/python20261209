# range(3)은 0, 1, 2를 차례대로 제공합니다.
# i에 숫자가 하나씩 들어올 때마다 아래 문장을 실행합니다.
for i in range(3):
    print("안녕하세요", i)
print("종료")

# 문자열에서 문자를 하나씩 꺼냅니다.
for ch in "Python":
    print(ch, end=" ")

list = [1,3,2,9,8,5]
sum = 0
max = 0
for num in list : 
    sum += num
    if max < num :
        max = num
print("전체 합 : ", sum)
print("평균 : ", (sum / len(list)))
print("큰 값 : ", max)
# print("큰 값 : ", max(list))

# 구구단
# for i in range(2,10):
#     for y in range(1,10):
#         print(f"{i} * {y} = {i*y}")
#     print()

# # 반복을 시작하기 전에 숫자를 준비합니다.
# i = 1
# # i가 3 이하인 동안 반복합니다.
# while i <= 3:
#     print(i)
#     i += 1

# 종료 명령을 받을 때까지 반복합니다.
# while True:
#     command = input("명령: ")
#     if command == "종료":
#         break
#     print("입력한 명령:", command)
# print("프로그램 종료")

# 번호를 1부터 시작하도록 지정합니다.
for index, name in enumerate(["사과", "바나나", "포도"], start=1):
    print(index, name)

num = int(input("숫자 입력 : " ))
result = 1
for i in range(num, 0, -1) :
    result *= i
print(result)