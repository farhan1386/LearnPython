"""Class inheritance, super(), and method overriding (polymorphism)."""


class Animal:
    def __init__(self, name: str) -> None:
        self.name = name

    def speak(self) -> str:
        return "Some generic sound"


class Dog(Animal):
    def __init__(self, name: str, breed: str) -> None:
        super().__init__(name)
        self.breed = breed

    def speak(self) -> str:
        return f"{self.name} ({self.breed}) says: Woof!"


class Cat(Animal):
    def speak(self) -> str:
        return f"{self.name} says: Meow!"


if __name__ == "__main__":
    pets: list[Animal] = [Dog("Bruno", "Labrador"), Cat("Misty")]
    for pet in pets:
        print(pet.speak())