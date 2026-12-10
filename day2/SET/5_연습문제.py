# # 1. 기차역 안내 프로그램
# stations = ("서울", "광명", "천안아산", "대전", "동대구", "부산")
# print(f"첫번째 역 : {stations[0]}")
# print(f"마지막 역 : {stations[-1]}")
# print(f"전체 역 : {len(stations)}")
# print(f"중간 정차 역 : {stations[2:5]}")
# station = input("역 이름 입력 :")
# if station in stations:
#     print(station, stations.index(station) + 1, "번째 역입니다.")
# else:
#     print("운행하지 않는 역입니다.")

# # 2. 사물함 이용 관리
# lockers = {101: "민수", 102: "", 103: "지영", 104: ""}
# while True :
#     num = int(input("사물함 번호(종료: 0):"))
#     if num == 0:
#         break
#     if num not in lockers:
#         print("존재하지 않는 사물함입니다.")
#     elif lockers[num] == "":
#         name = input("이용자 이름: ")
#         lockers[num] = name
#         print(f"{num}번 사물함 배정 완료")
#     else:
#         print("현재 이용자:", lockers[num])
#         answer = input("반납하시겠습니까? (y/n): ")
#         if answer == "y":
#             lockers[num] = ""
#             print(f"{num}번 사물함 반납 완료")
# count = 0
# for num in lockers:
#     if lockers[num] == "":
#         print(f"{num}번 비어있음")
#         count = count + 1
#     else:
#         print(f"{num}번: {lockers[num]}")
# print(f"빈 사물함: {count}")

# # 3. 캠핑 준비물 점검
# required = {"텐트", "침낭", "랜턴", "물", "의자"}
# packed = {"텐트", "랜턴", "물", "카메라"}
# print("챙긴 필수 준비물:", sorted(required & packed))
# print("빠진 준비물:", sorted(required - packed))
# print("추가 준비물:", sorted(packed - required))
# name = input("새로 챙긴 물건: ")
# packed.add(name)
# end = required - packed
# print("남은 준비물:", sorted(end))
# print(f"남은 준비물 갯수: {len(end)}개")
# if len(end) == 0:
#     print("출발 준비 완료")
# else:
#     print("준비물이 부족합니다.")

# 4. 교통카드 잔액 관리
balances = {"민수": 3000, "지영": 1000, "수빈": 5000}
fares = (
    ("버스", 1500),
    ("지하철", 1400),
    ("마을버스", 1200)
)
rides = [
    ("민수", "버스"),
    ("지영", "지하철"),
    ("수빈", "마을버스"),
    ("민수", "지하철"),
    ("현우", "버스"),
    ("수빈", "택시")
]

# 쉽게 검색할 수 있게 튜플을 딕셔너리로
fare_dict = dict(fares)

# 건수
count = 0

# 차감 금액
total = 0

for name, transport in rides:

    if name not in balances:
        print(f"{name} / {transport}: 미등록 카드")
        continue

    if transport not in fare_dict:
        print(f"{name} / {transport}: 이용 불가")
        continue

    # 요금
    fare = fare_dict[transport]

    # 사람별 잔액이 요금보다 적은지 확인
    if balances[name] < fare:
        print(f"{name} / {transport}: 잔액 부족")
        continue

    balances[name] -= fare
    count += 1
    total += fare
    print(f"{name} / {transport}: 이용 완료 (잔액 {balances[name]}원)")

print()
print(f"성공한 이용: {count}건")
print(f"총 차감 금액: {total}원")

for name, balance in balances.items():
    # 사람별 최종 잔액을 출력
    print(f"{name}: {balance}원")
print(f"총 차감 금액: {total}원")