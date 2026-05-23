"""
Liskov's Substitution Principle
The principle was introduced by Barbara Liskov in 1987. According to this principle, "derived or child classes
 must be able to replace their base or parent classes". This ensures that any subclass can be used in place of
its parent class without causing unexpected behavior in the program.
"""

from abc import ABC, abstractmethod


class Shape(ABC):
    @abstractmethod
    def area(self):
        pass


class Ractangle(Shape):
    def __init__(self, length, breadth):
        self.length = length
        self.breadth = breadth

    def area(self):
        return self.length * self.length


class Square(Shape):
    def __init__(self, side):
        self.side = side

    def area(self):
        return self.side * self.side


if __name__ == "__main__":
    square = Square(10)
    print(square.area())
