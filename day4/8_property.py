class Student:
    def __init__(self, score):
        # 초기값도 setter를 통해 검증합니다.
        self.score = score

    @property
    def score(self):
        return self._score

    @score.setter
    def score(self, value):
        # 점수는 0~100 사이여야 합니다.
        if not 0 <= value <= 100:
            raise ValueError("점수 범위 오류")
        self._score = value

hong = Student(90)
hong.score = 95
print(hong.score)