from abc import ABC, abstractmethod

class Animal(ABC):
    @abstractmethod
    def eat(self):
        pass

    @abstractmethod
    def sleep(self):
        pass


class Lion(Animal):
    def eat(self):
        return ("Лев ест  мясо")

    def sleep(self):
        return ("Лев спит 8 часов")


class Elephant(Animal):
    def eat(self):
        return ("Слон ест траву")

    def sleep(self):
        return ("Слон спит стоя")


class Snake(Animal):
    def eat(self):
        return ("Змея ест мышей")

    def sleep(self):
        return ("Змея спит свернувшись")


animals = [Lion(), Elephant(), Snake()]

for animal in animals:
    print(animal.eat())
    print(animal.sleep())

