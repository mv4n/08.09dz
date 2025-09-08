from abc import ABC, abstractmethod

class Pet(ABC):
    def __init__(self, name, satiety=50, energy=50):
        self.name = name
        self.satiety = satiety
        self.energy = energy

    def sleep(self):
        self.energy = 100
        print(f"{self.name} відпочив і тепер енергія = {self.energy}")

    def eat(self, food_amount):
        self.satiety += food_amount
        if self.satiety > 100:
            self.satiety = 100
        print(f"{self.name} поїв і тепер ситість = {self.satiety}")

    @abstractmethod
    def play(self, activity_level):
        pass

    def make_sound(self):
        pass


class Cat(Pet):
    def play(self, activity_level):
        if self.satiety > 60:
            self.energy -= 2 * activity_level
            self.satiety -= activity_level
            if self.energy < 0:
                self.energy = 0
            if self.satiety < 0:
                self.satiety = 0
            print(f"{self.name} погралася. Енергія: {self.energy}, Ситість: {self.satiety}")
        else:
            print(f"{self.name} замало ситий для гри.")

    def make_sound(self):
        print("Мяу")

    def catch_mouse(self):
        if self.energy > 30:
            if self.satiety > 40:
                print(f"{self.name} грається з мишею")
            else:
                print(f"{self.name} з'їдає мишу")
        else:
            print(f"{self.name} занадто втомлений, щоб ловити мишу.")


class Dog(Pet):
    def play(self, activity_level):
        if self.satiety > 15:
            self.energy -= activity_level // 2
            self.satiety -= activity_level // 2
            if self.energy < 0:
                self.energy = 0
            if self.satiety < 0:
                self.satiety = 0
            print(f"{self.name} погрався. Енергія: {self.energy}, Ситість: {self.satiety}")
        else:
            print(f"{self.name} замало ситий для гри.")

    def make_sound(self):
        print("Гав")

    def fetch_ball(self):
        if self.satiety > 10:
            self.energy -= 5
            if self.energy < 0:
                self.energy = 0
            print(f"{self.name} зловив м’яч . Енергія: {self.energy}")
        else:
            print(f"{self.name} замало ситий, щоб ловити м’яч.")


my_cat = Cat("Мурка")
my_cat.make_sound()
my_cat.play(20)
my_cat.catch_mouse()
my_cat.eat(30)
my_cat.sleep()

my_dog = Dog("Бобік")
my_dog.make_sound()
my_dog.play(10)
my_dog.fetch_ball()
my_dog.eat(20)
my_dog.sleep()
