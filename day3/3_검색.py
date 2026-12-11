text = "banana"
# na가 처음 등장하는 위치는 2입니다.
print(text.find("na"))
print(text.index("na"))
print(text.find("z"))
# print(text.index("z"))

if text.find("z") == -1 :
    print("해당 문자열 없음") # 이런식으로 사용할수있음

if text.find("b") != -1:
    print("있다")
else :
    print("없다")

if "b" in text :
    print("있다")
else :
    print("없다")

# 공백이 여러 개 있어도 기본 split은 단어만 꺼냅니다.
print("  red   blue  ".split())
# 쉼표가 연속되면 빈 문자열도 결과에 들어갑니다.
print("a,,b".split(","))
# 최대 한 번만 나눕니다.
print("a:b:c".split(":", 1))