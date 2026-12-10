# 파이썬 dict 자체가 JSON 문자열인 것은 아닙니다.
members = [
    {"id": 1, "name": "민수", "scores": [80, 90]},
    {"id": 2, "name": "지우", "scores": [100, 90]}
]
# 리스트의 첫 회원에서 name 키를 찾습니다.
print(members[0]["name"])
# 두 번째 회원의 첫 번째 점수를 조회합니다.
print(members[1]["scores"][0])

# 회원 ID를 키로 사용하면 ID로 바로 찾을 수 있습니다.
members = {1: {"name": "민수"}, 2: {"name": "지우"}}
print(members[2]["name"])