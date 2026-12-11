visitors = [
    ("민수", 25),
    ("지영", 12),
    ("수빈", 7),
    ("현우", 67),
    ("지민", 17)
]

def get_price(age) :
    if age < 8 :
        return 0
    if 8 <= age < 19 :
        return 10000
    if 19 <= age < 65 :
        return 20000
    if age >= 65 :
        return 5000

total = 0
free = 0
all = 0
for name, age in visitors :
    price = get_price(age)
    total += price
    all += 1

    if price == 0 :
        free += 1
        print(f"{name} ({age}세): 무료")
    else :
        print(f"{name} ({age}세): {price:,}원")

print(f"전체 방문객: {all}명")
print(f"무료 입장객: {free}명")
print(f"총 입장료: {total:,}원")