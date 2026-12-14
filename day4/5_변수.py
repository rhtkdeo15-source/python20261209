class Student:
    school = "파이썬 학교"
    count = 0

    def __init__(self, name):
        self.name = name
        # 학생 객체가 만들어질 때마다 클래스의 개수를 늘립니다.
        Student.count += 1

print(Student.school)

hong = Student("홍길동")
print(hong.count)
kim = Student("김철수")
hong.school = "자바 학교"
print(hong.school)
print(kim.school)