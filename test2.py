class Animal:
    def __init__(self, name):
        self.name = name


class Dog(Animal):
    def __init__(self, name, color):
        super().__init__(name)
        self.color = color


class Vivcharka(Dog):
    def __init__(self, sound):
        self.sound = sound

dog = Dog("Бобік", "Чорний")
cat = Vivcharka("Gav")

print(dog.name, dog.color)
print(cat.sound)