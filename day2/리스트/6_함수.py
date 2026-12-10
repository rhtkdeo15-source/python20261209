# scores = [80, 95, 70, 85]
# # 점수의 합계와 개수를 구합니다.
# total = sum(scores)
# count = len(scores)
# if count > 0:
#     print(f"평균: {total / count:.2f}")
#     print("최고점:", max(scores))
#     print("최저점:", min(scores))
# print("합계:", total)

# scores = [80, 50, 90]
# # 점수를 하나씩 꺼냅니다.
# for score in scores:
#     print(score)
# # 번호와 점수를 함께 꺼냅니다.
# for index, score in enumerate(scores):
#     print(f"{index + 1}번 학생: {score}점")
# # 실제 리스트에 있는 값을 5점씩 올립니다.
# for i in range(len(scores)):
#     scores[i] += 5
# print(scores)

numbers = [30, 10, 50, 20]
# 원본을 유지한 채 새 리스트를 얻습니다.
# ordered = sorted(numbers)
# print(numbers, ordered)

# # 원본을 오름차순으로 정렬합니다.
# numbers.sort()
# print(numbers)

# # 큰 값부터 나오도록 내림차순으로 정렬합니다.
# numbers.sort(reverse=True)
# print(numbers)

# 현재 순서만 반대로 뒤집습니다.
numbers.reverse()
print(numbers)