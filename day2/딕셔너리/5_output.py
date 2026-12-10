scores = {"국어": 90, "영어": 80, "수학": 100}
# 키만 순회합니다.
for subject in scores:
    print(subject)

for score in scores.values() :
    print(score, end=" ")
print()
# 키와 값을 동시에 꺼냅니다.
for subject, score in scores.items():
    print(f"{subject}: {score}점")