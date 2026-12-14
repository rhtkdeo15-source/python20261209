class Student :
    def __init__(self, name, stu_no):
        self.name = name
        self.stu_no = stu_no

hong = Student("홍길동", "1234")
kim = Student("김철수", "5678")

print(hong.name)