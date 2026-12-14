class Student :

    def study(self) :
        print(f"{self.name} 공부를 합니다.")

hong = Student()
hong.name = "홍길동"

kim = Student()
kim.name = "김철수"

hong.study()
kim.study()

Student.study(hong)

print(hong is kim)