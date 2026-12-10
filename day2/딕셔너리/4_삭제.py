student = {"name": "민수", "age": 20, "score": 90}
removed = student.pop("age") # 삭제한 값을 따로 보관
print(removed)

removed = student.pop("phone", "없음") # 없는 키도 안전하게 처리
print(removed)

del student["score"]
print(student)
student.clear()
print(student)