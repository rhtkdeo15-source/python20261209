student = {"name": "민수", "score": 80}
student["age"] = 20 # 없는 키 추가
student["score"] = 95 # 기존 키 수정

print(student)

student.update({"city": "인천", "age": 21}) # 여러 정보 반영
print(student)

# 키가 없을 때만 기본값을 추가합니다.
student.setdefault("grade", "미정")
print(student)