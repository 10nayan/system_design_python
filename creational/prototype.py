"""
Prototype allows us to hide the complexity of making new instances from the client. The concept
is to copy an existing object rather than creating a new instance from scratch, something that
may include costly operations. Below is when to use Prototype Method:

Use the Prototype pattern when a system should be independent of how its products are created,
composed, and represented; and
When the classes to instantiate are specified at run-time, for example, by dynamic loading.
To avoid building a class hierarchy of factories that parallels the class hierarchy of products.
"""

from abc import ABC, abstractmethod


class Shape(ABC):
    @abstractmethod
    def clone(self):
        pass

    @abstractmethod
    def draw(self):
        pass


class Circle(Shape):
    def __init__(self, colour):
        self.colour = colour

    def clone(self):
        return Circle(self.colour)

    def draw(self):
        print(f"Drwaing a {self.colour} circle")


class ShapeClient:
    def __init__(self, shape_prototype):
        self.shape_prototype = shape_prototype

    def create_shape(self):
        return self.shape_prototype.clone()


if __name__ == "__main__":
    circle_prototype = Circle("red")
    client = ShapeClient(circle_prototype)
    red_circle = client.create_shape()
    red_circle.draw()
