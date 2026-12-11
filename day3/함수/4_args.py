#         인자값 앞 * 이 중요
def total(*args) :
    print(args)
    return sum(args)

result = total(3,5,2,4,5,7,9,1)
print(result)

def introduce(name, *hobbies):
    print(name)
    for hobby in hobbies:
        print(hobby, end=" ")

introduce("민수", "축구", "독서")