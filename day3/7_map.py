text = "10 20 30"
parts = text.split()
print(parts)

numbers = []
for part in parts:
    numbers.append(int(part))
print(numbers)

numbers = list(map(int, parts))
print(numbers)