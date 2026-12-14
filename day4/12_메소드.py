class Product:
    tax_rate = 10

    def __init__(self, price):
        self.price = price

    def total(self):
        return self.price + self.price * self.tax_rate // 100

    @classmethod
    def from_text(cls, text):
        # 문자열을 숫자로 바꿔 해당 클래스의 객체를 만듭니다.
        return cls(int(text))

    @staticmethod
    def valid_price(price):
        return price >= 0

product = Product.from_text("10000")
print(product.total())
print(Product.valid_price(-1))