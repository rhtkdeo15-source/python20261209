# 세 값을 하나의 튜플에 담습니다.
student = "민수", 20, 90
print(student)
# 순서대로 이름, 나이, 점수에 넣습니다.
name, age, score = student
print(name, age, score)

# 별표 변수는 남은 항목을 리스트로 받습니다.
first, *rest = (10, 20, 30, 40)
print(first, rest)