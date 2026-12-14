class Student :
    def __init__(self, name, stu_no):
        self.name = name
        self.stu_no = stu_no

a = Student("홍길동", "1234")
b = Student("김철수", "5678")
c = Student("박영희", "9876")

student = [a, b, c]
for s in student : 
    print(f"{s.name} : {s.stu_no}")


# b = a
# b.name = "김철수"
# print(a.name)