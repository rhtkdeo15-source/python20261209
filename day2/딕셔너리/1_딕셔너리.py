# 각 정보에 알아보기 쉬운 이름표를 붙입니다.
student = {"name": "민수", "age": 20, "score": 90}
print(student["name"]) # name 키의 값
print(student["score"])
print(len(student)) # 키-값 쌍의 개수
# 빈 딕셔너리는 {} 또는 dict()로 만듭니다.
print(type({}).__name__)