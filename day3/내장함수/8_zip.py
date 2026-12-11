# zip할때 길이가 다르면 길이가 작은쪽으로 자동으로 맞춰진다
names = ["민수", "지우", "유나"]
scores = [80, 90, 100]

for name, score in zip(names, scores):
    print(name, score)

for i, name in enumerate(names, start=1) :
    print(f"{i}번째 : {name}")