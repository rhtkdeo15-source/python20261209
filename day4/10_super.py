class Person:
    def __init__(self, name):
        self.name = name

class Student(Person):
    def __init__(self, name, score):
        # 부모가 이름을 저장하도록 합니다.
        super().__init__(name)
        # 학생에게만 필요한 점수를 저장합니다.
        self.score = score

student = Student("민수", 90)
print(student.name, student.score)