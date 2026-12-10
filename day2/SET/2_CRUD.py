tags = {"Python", "Java"}
tags.add("Python") # 이미 있으므로 변화 없음
tags.add("Node.js")
tags.update(["SQL", "HTML"])
print(tags)

tags.remove("Java") # 있는 원소 삭제 remove는 확실하게 있는 애들만 삭제
tags.discard("CSS") # 없어도 오류 없음
tags.discard("HTML")
print(tags)