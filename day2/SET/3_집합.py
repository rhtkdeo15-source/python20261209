a = {1, 2, 3}
b = {3, 4, 5}
print("합집합:", sorted(a | b))
print("교집합:", sorted(a & b))

print("A-B:", sorted(a - b))
print("B-A:", sorted(b - a))

print("대칭차:", sorted(a ^ b))