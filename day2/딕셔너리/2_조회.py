student = {"name": "민수", "score": 90}
print(student["name"])
# print(student["phone"])

print(student.get("phone")) # 없는 키는 None
print(student.get("phone", "미등록")) # 원하는 기본값 없으면 대채 값 리턴 가능
print(student.get("score", "미등록")) # 값이 있으면 valuse리턴
print("score" in student) # 키가 있는지 검사
print("민수" in student.values()) # 값이 있는지 검사 (values도 검사가능)