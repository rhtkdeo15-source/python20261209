text = "hELLO python"
# 모든 글자를 대문자 또는 소문자로 바꿉니다.
print(text.upper())
print(text.lower())
# 첫 글자를 대문자로, 나머지를 소문자로 바꿉니다.
print(text.capitalize())
# 단어마다 첫 글자를 대문자로 바꿉니다.
print(text.title())
# 원본은 그대로입니다.
print(text)

# 특정 문자 집합을 양쪽 끝에서 제거할 수도 있습니다.
print("***공지***".strip("*"))

# 접두사와 접미사가 정확히 일치할 때만 제거합니다.
print("ID-100".removeprefix("ID-"))
print("report.txt".removesuffix(".txt"))