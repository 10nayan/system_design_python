"""
The Bridge Design Pattern is a structural design pattern that separates an abstraction from its implementation
so that both can vary independently. It helps avoid tight coupling between abstraction and implementation,
making the system more flexible and extensible.

Decouples abstraction from implementation using composition instead of inheritance, allowing both to be
developed and extended independently.
Ensures changes in implementation do not affect client code, improving flexibility and maintainability.
"""

from abc import ABC, abstractmethod


class Workshop(ABC):
    @abstractmethod
    def work(self):
        pass


class Produce(Workshop):
    def work(self):
        print("Produced")


class Assemble(Workshop):
    def work(self):
        print("Assembled")


class Vehicle(ABC):
    def __init__(self, workshop1, workshop2):
        self.workshop1 = workshop1
        self.workshop2 = workshop2

    @abstractmethod
    def manufacture(self):
        pass


class Car(Vehicle):
    def manufacture(self):
        print("Manufacturing Car")
        self.workshop1.work()
        self.workshop2.work()


class Bike(Vehicle):
    def manufacture(self):
        print("Manufacturing Bike")
        self.workshop1.work()
        self.workshop2.work()


if __name__ == "__main__":
    car = Car(Produce(), Assemble())
    car.manufacture()

    bike = Bike(Produce(), Assemble())
    bike.manufacture()
