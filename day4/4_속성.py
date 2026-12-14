class Counter :
    def __init__(self):
        self.count = 0

    def increase(self, amount=1):
        self.count += amount

    def get_count(self):
        return self.count

c = Counter()
c.increase()
print(c.get_count())

c.increase(4)
print(c.get_count())