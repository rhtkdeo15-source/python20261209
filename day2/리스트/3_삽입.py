fruits = ["사과"]
# 맨 뒤에 바나나 한 개를 추가합니다.
fruits.append("바나나")
print(fruits)
# 맨 앞에 포도를 끼워 넣습니다.
fruits.insert(0, "포도")
print(fruits)
# 두 과일을 각각 추가합니다.
fruits.extend(["딸기", "수박"])
print(fruits)

a = [1, 2]
b = [1, 2]
# append는 리스트 자체를 항목 하나로 넣습니다.
a.append([3, 4])
print(a)
b.extend([3, 4])
print(b)