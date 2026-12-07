class Animal:
    def __init__(self, name, age):
        if type(age) != int or age < 0:
            raise  ValueError('Возраст должен быть полижетельным целым числом.')
        self.name = name
        self.age = age

    def speak(self):
        return 'Звук животного'

class Cat(Animal):
    def __init__(self, name, age, color):
        super().__init__(name, age)
        self.color = color

    def speak(self):
        return 'Мяу'

class Dog(Animal):
    def __init__(self, name, age, breed):
        super().__init__(name, age)
        self.breed = breed

    def speak(self):
        return 'Гав'

class Zoo:
    def __init__(self):
        self.animals = []

    def add_animal(self, animal):
        self.animals.append(animal)

    def voices(self):
        voices = []
        for animal in self.animals:
            voices.append(animal.speak())
        return voices

zoo = Zoo()
zoo.add_animal(Cat("Мурка", 2, "рыжий"))
zoo.add_animal(Dog("Шарик", 4, "дворняга"))
zoo.add_animal(Dog("Барбос", 1, "овчарка"))
zoo.add_animal(Dog("Снежок", 5, "белый"))
print(zoo.voices())