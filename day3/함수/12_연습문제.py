# 도서명과 대출 가능한 수량
books = {
    "파이썬": 3,
    "자바": 2,
    "데이터베이스": 1,
    "HTML": 0
}

# 회원 이름, 도서명, 대출 신청 수량
requests = [
    ("민수", "파이썬", 2),
    ("지영", "자바", 1),
    ("수빈", "파이썬", 2),
    ("현우", "HTML", 1),
    ("지민", "데이터베이스", 1),
    ("유진", "리액트", 1),
    ("서준", "자바", 1)
]

def check_available(books, title, count) :
    if title not in books :
        return False, "존재하지 않는 도서"
    if books[title] == 0 :
        return False, "남은 도서 없음"
    if count > books[title] :
        return False, "수량 부족"
    return True, "대출 성공"

def borrow_book(books, title, count=1):
    books[title] = books[title] - count

success = 0
fail = 0
total_books = 0
print("===== 도서 대출 처리 결과 =====")
for name, title, count in requests :
    ok, msg = check_available(books, title, count)
    if ok :
        borrow_book(books, title, count)
        success += 1
        total_books += count
        print(f"{name} / {title} {count}권: {msg}")
    else :
        fail += 1
        print(f"{name} / {title} {count}권: 대출 실패 ({msg})")
print("===== 대출 결과 집계 =====")
print(f"전체 대출 신청: {len(requests)}건")
print(f"대출 성공: {success}건")
print(f"대출 실패: {fail}건")
print(f"총 대출 도서: {total_books}권")
print("===== 남은 도서 현황 =====")
for title in books :
    if books[title] == 0 :
        print(f"{title}: {books[title]}권 (대출 불가)")
    else :
        print(f"{title}: {books[title]}권")