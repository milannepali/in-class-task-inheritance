# Create Base class Animal
class Animal:
    def __init__(self, name, species):
        self.name = name
        self.species = species
        print(f"The animal name is {self.name} with species {self.species}")

    def make_sound(self):
        print("some animal sound")

    def show_info(self):
        print(f"Name: {self.name}, Species: {self.species}")


# Subclass of Animal
class Lion(Animal):
    def __init__(self, name):
        super().__init__(name, "Lion")

    def make_sound(self):
        print("roar")


class Elephant(Animal):
    def __init__(self, name):
        super().__init__(name, "Elephant")

    def make_sound(self):
        print("trumpet")


class Snake(Animal):
    def __init__(self, name):
        super().__init__(name, "Snake")

    def make_sound(self):
        print("hiss")


# Zoo class
class Zoo:
    def __init__(self):
        self.animals = []

    def add_animal(self, animal):
        self.animals.append(animal)

    def display_info(self):
        print(f"\nThe zoo has {len(self.animals)} animals:")
        for animal in self.animals:
            animal.show_info()

    def make_all_sounds(self):
        print("\nAnimal sounds in the zoo:")
        for animal in self.animals:
            animal.make_sound()


# Create animals and add to zoo
zoo = Zoo()
lion = Lion("Simba")
elephant = Elephant("Jange")
snake = Snake("Rango")

zoo.add_animal(lion)
zoo.add_animal(elephant)
zoo.add_animal(snake)

zoo.make_all_sounds()
