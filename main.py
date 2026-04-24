# 1
class Robot:
    def __init__(self, name, energy):
        self.name = name
        self.energy = energy

    def work(self):
        if self.energy > 0:
            print("Robot ishlayapti")
        else:
            print("Energiya yo‘q")



r1 = Robot("Robo1", 10)
r1.work()

r2 = Robot("Robo2", 0)
r2.work()


2
class Pet:
    def __init__(self, name, hunger):
        self.name = name
        self.hunger = hunger

    def feed(self):
        if self.hunger > 0:
            print("Tom toydi")

r1 = Pet("Robo1", 10)
r1.feed()


3
class Delivery:
    def __init__(self, status):
        self.status = status

    def chek(self):
        if self.status == "delivered":
            print("Yetkazildi")
        else:
            print("Yo‘lda")


r1 = Delivery("dle")
r1.chek()


# 4
class Quiz:
    def __init__(self, correct):
        self.correct = correct

    def result(self):
        if self.correct == 5:
            print("Oting")
        else:
            print("yiqiding")


r1 = Quiz(input("ball kirit: "))
r1.result()

# 5
class WeatherApp:
    def __init__(self, weather):
        self.weather = weather

    def show(self):
        if self.weather == 0:
            print("Bugun yomg‘ir")


r1 = WeatherApp(0)
r1.show()
