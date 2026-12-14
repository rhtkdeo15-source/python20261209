class Animal:
    def eat(self):
        print("먹이를 먹습니다.")

# Dog는 Animal의 기능을 물려받습니다.
class Dog(Animal):
    def bark(self):
        print("멍멍")

dog = Dog()
dog.eat()
dog.bark()