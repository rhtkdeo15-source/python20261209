required = {"read", "write"}
user_permissions = {"read", "write", "delete"}
print(required <= user_permissions) # '<=' 부분집합
print(user_permissions >= required) # '>=' 상위집합

values = [3, 1, 3, 2, 1]
print(set(values))