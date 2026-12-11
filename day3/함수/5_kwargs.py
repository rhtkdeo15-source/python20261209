#             인자값 앞에 **이면 딕셔너리로 반환
def show_info(**kwargs) :
    print(kwargs, type(kwargs))
    for k, v in kwargs.items() :
        print(f"{k} : {v}")
show_info(name="홍길동", age=30, addr="인천")