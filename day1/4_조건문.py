#score = int(input("점수입력 : "))
#if score >= 60 :
# 들여쓰기 안되있으면 조건문 밖에 있다고 인지, :필수
#    print("합격")
#    print("축하~~")

# number = int(input("숫자 입력 : "))

# if number % 2 == 0 :
#    print("짝수")
# else :
#    print("홀수")

# score = int(input("점수: "))
# 높은 점수부터 검사해야 정확한 등급이 나옴. elif = else if의 줄임말


# if 0 <= score <= 100 :
#     if score >= 90 :
#        print("A")
#     elif score >= 80 :
#        print("B")
#     elif score >= 70 :
#        print("C")
#     else :
#        print("D")
# else : 
#    print("잘못된 값")

# 문자열 앞뒤 공백을 제거합니다.
# name = input("이름: ").strip()
# 빈 문자열이라면 거짓으로 평가됩니다.
# if name:
#    print(f"{name}님 환영합니다.")
# else:
#    print("이름을 입력해 주세요.")

# score = 50
# # 조건이 참이면 합격, 거짓이면 불합격을 저장합니다.
# result = "합격" if score >= 60 else "불합격"
# print(result)


# pass 아무 동작도 안하고 자리를 채워놓는 용도
is_admin = True
if is_admin:
    # 관리자 기능은 나중에 구현할 예정입니다.
    pass
else:
    print("일반 사용자일때 기능 ~~~")
print("프로그램 계속 실행")