names = ["민수", "지수", "민수", "영희"]
# 이름이 있는지 참 또는 거짓으로 확인합니다.
print("민수" in names)
print("철수" not in names)

# 처음 등장하는 위치와 등장 횟수를 구합니다.
print(names.index("민수"))
print(names.count("민수"))
print(len(names))

name = input("이름 입력 : ")
# 없는 값을 index로 찾으면 오류가 나므로 먼저 검사합니다.
if name in names:
    print("있다")
else:
    print("찾을 수 없습니다.")