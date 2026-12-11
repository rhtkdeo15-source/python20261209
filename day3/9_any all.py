scores = [55, 80, 95]
# 각 점수가 60점 이상인지 검사합니다.
checks = [score >= 60 for score in scores]
print(checks)

print(any(checks)) # 결과중 하나만 True면 True
print(all(checks)) # 전부다 참일때만 True

# 빈 데이터의 결과도 기억해 두세요.
print(any([]))
print(all([])) # 아무꺼도 없으면 True로 인식(먼저 빈값인지 아닌지 체크후 사용하는게 유용)