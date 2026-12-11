words = ["Python", "is", "not", "fun"]
# 단어 세 개를 공백으로 연결합니다.
print(" ".join(words))

# 슬래시를 사이에 넣어 연결합니다.
print("/".join(["2026", "12", "04"]))

# 정수는 먼저 문자열로 바꿉니다.
numbers = [10, 20, 30]
texts = [str(n) for n in numbers] # ['10', '20', '30']
print(", ".join(texts))

filename = "photo.JPG"
# 확장자를 소문자로 통일한 뒤 확인합니다.
if filename.lower().endswith((".jpg", ".png")):
    print("JPG 이미지입니다.")