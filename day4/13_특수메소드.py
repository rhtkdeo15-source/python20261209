class Cart:
    def __init__(self, items):
        self.items = list(items)

    def __str__(self):
        return f"장바구니: {len(self.items)}개"

    def __repr__(self):
        return f"Cart({self.items!r})"

    def __len__(self):
        return len(self.items)

cart = Cart(["사과", "배"])
print(cart)
print(repr(cart))
print(len(cart))