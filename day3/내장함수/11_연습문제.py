emails = [
    "  USER01@gmail.com  ",
    "user02@naver.com",
    "USER01@GMAIL.COM",
    "hello123",
    "  user03@daum.net ",
    "user04@naver.com",
    "test@",
    "USER02@NAVER.COM",
    "admin@gmail.com"
]

valid_emails = set()

invalid_count = 0 # 유효x
duplicate_count = 0 # 중복

domain_count = {} # 도메인별 개수

for email in emails :
    email = email.strip().lower()

    if email.count("@") != 1 :
        invalid_count += 1
        continue

    user_id, domain = email.split("@")

    if user_id == "" or domain == "" :
        invalid_count += 1
        continue

    if "." not in domain :
        invalid_count += 1
        continue 


    if email in valid_emails :
        duplicate_count += 1
        continue

    valid_emails.add(email)
    if domain in domain_count :
        domain_count[domain] += 1
    else :
        domain_count[domain] = 1

print()
print("===== 유효한 이메일 목록 =====")
valid_list = sorted(valid_emails)
for i, email in enumerate(valid_list, 1) : 
    print(f"{i}. {email}")

print()
print("===== 이메일 검사 결과 =====")
print(f"전체 이메일: {len(emails)}개")
print(f"잘못된 이메일: {invalid_count}개")
print(f"제거된 중복 이메일: {duplicate_count}개")
print(f"최종 유효한 이메일: {len(valid_emails)}개")

print()
print("===== 도메인별 회원 수 =====")
for domain, count in domain_count.items() :
    print(f"{domain} : {count}개")