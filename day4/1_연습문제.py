def analyze_workout(name, *minutes):
    total_days = len(minutes)
    total_time = sum(minutes)
    
    avg_time = total_time / total_days
    
    max_time = max(minutes)
    
    goal_days = 0
    for m in minutes:
        if m >= 30:
            goal_days += 1
            
    achievement_rate = (goal_days / total_days) * 100

    if achievement_rate >= 80:
        grade = "우수"
    elif achievement_rate >= 50:
        grade = "보통"
    else:
        grade = "노력 필요"
        
    print(f"회원 이름: {name}")
    print(f"전체 운동 일수: {total_days}일")
    print(f"총 운동 시간: {total_time}분")
    print(f"평균 운동 시간: {avg_time:.1f}분")
    print(f"최대 운동 시간: {max_time}분")
    print(f"목표 달성 일수: {goal_days}일")
    print(f"목표 달성률: {achievement_rate}%")
    print(f"평가: {grade}\n")

print("===== 회원별 운동 기록 =====\n")
analyze_workout("민수", 30, 45, 60)
analyze_workout("지영", 20, 15, 40, 25)
analyze_workout("수빈", 60, 90)
analyze_workout("현우", 10, 30, 50, 20, 40)