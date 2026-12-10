colors = ("빨강", "초록", "파랑", "빨강")
print(colors[1:3]) # 1번부터 2번까지
print(colors.count("빨강")) # 등장 횟수
print(colors.index("파랑")) # 처음 발견된 위치
# +는 원본을 변경하지 않고 새로운 튜플을 만듭니다.
new_colors = colors + ("노랑",)
print(colors)
print(new_colors)

# 튜플 안의 리스트는 여전히 수정할 수 있습니다.
data = ([1, 2], "고정")
data [0][0] = 99
data[0].append(3)
print(data)