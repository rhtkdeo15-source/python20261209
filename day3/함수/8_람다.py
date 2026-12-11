# add = lambda a,b : a+b
# print(add(1,3))

def double(n) :
    return n*2

numbers = [1, 2, 3, 4, 5]
list = list(map(lambda n : n*2,numbers))
print(list)