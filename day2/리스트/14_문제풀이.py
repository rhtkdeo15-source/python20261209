seats = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0]

print("===== 영화관 좌석 예약 =====")
print("좌석 번호: 1 2 3 4 5 6 7 8 9 10")
print("좌석 상태:", *["O" for s in seats])

while True:
    num = int(input("예약할 좌석 번호(종료: 0): "))
    if num == 0 :
        break        
    elif num < 1 or num > 10 :
        print("잘못된 좌석 번호입니다.")
    elif seats[num - 1] == 1 :
        print("이미 예약된 좌석입니다.")
    else :
        seats[num - 1] = 1
        print(f"{num}번 좌석이 예약되었습니다.")

        print("좌석 번호: 1 2 3 4 5 6 7 8 9 10")
        print("좌석 상태:", *["O" if s == 0 else "X" for s in seats])

print("=====프로그램 종료=====")
print(f"총 예약 좌석: {seats.count(1)}")
print(f"남은 좌석: {seats.count(0)}")
