# 일주일 동안 걸은 걸음수를 리스트에 넣습니다
steps = [4500, 8200, 6100, 10500, 7500, 12000, 3800]
total = sum(steps)
print(f"총 걸음 수: {total}")
count = len(steps)
if count > 0:
    print(f"평균 걸음 수: {total / count:.1f}")
    print("최고 걸음 수:", max(steps))
    print("최저 걸음 수:", min(steps))
a = 0
for step in steps :
    if step >= 8000 :
        a += 1
print(f"목표 달성 일수 : {a}")