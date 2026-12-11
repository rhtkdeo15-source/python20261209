scores = [80, 95, 70]
print(abs(-7))
print(round(3.14159, 2))
print(min(scores), max(scores))
print(sum(scores))
print(sorted(scores, reverse=True))
# sorted는 문자열도 글자 단위로 정렬한 리스트를 반환합니다.
print(sorted("cab"))
print("".join(sorted("cab")))
# round는 짝수에 가까운쪽으로 반올림 ex)2.5 => 앞자리가 이미 짝수라서 2로 내림, 3.5 => 앞자리가 홀수라서 4로 올림