class Student :
    def __init__(self):
        pass
    def study(self) :
        print(f"{self.stuNo}는 공부 중!")

hong = Student()
hong.stuNo = "1234"
hong.study()
kim = Student()

print(hong is kim)