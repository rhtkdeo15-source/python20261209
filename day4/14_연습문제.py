class SmartPhone :
    def __init__(self, model, battery):
        self.model = model
        self.battery = battery
    def show_info(self) :
        print(f"모델명 : {self.model} / 베터리 : {self.battery}")
    def charge(self, amount) :
        self.battery += amount
        if self.battery > 100 :
            self.battery = 100
        print(f"충전 완료 : {self.battery}%")
    def use(self, amount) :
        if amount > self.battery :
            print("베터리가 부족합니다")
        else :
            self.battery -= amount
            print(f"사용완료 : {self.battery}%")


phone1 = SmartPhone("갤럭시", 50)
phone2 = SmartPhone("아이폰", 80)

phone1.show_info()
phone1.charge(30)
phone1.use(20)
phone1.charge(50)
phone1.use(110)

print()

phone2.show_info()
phone2.use(30)
phone2.charge(10)

print("\n===== 최종 스마트폰 상태 =====")
phone1.show_info()
phone2.show_info()