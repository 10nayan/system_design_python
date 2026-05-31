"""
The Decorator Design Pattern allows adding new features to an object dynamically without changing its structure.
Instead of creating multiple variations, you wrap the original object with additional functionalities.
To add responsibilities to individual objects dynamically and transparently, that is, without affecting other objects.
For responsibilities that can be withdrawn.
When extension by subclassing is impractical. Sometimes a large number of independent extensions are possible and
would produce an explosion of subclasses to support every combination.
"""

from abc import ABC, abstractmethod


class Coffee(ABC):
    @abstractmethod
    def cost(self):
        pass

    @abstractmethod
    def description(self):
        pass


class SimpleCoffee(Coffee):
    def cost(self):
        return 10

    def description(self):
        return "Simple Coffee"


class CoffeeDecorator(Coffee):
    def __init__(self, coffee):
        self._coffee = coffee

    def cost(self):
        return self._coffee.cost()

    def description(self):
        return self._coffee.description()


class MilkDecorator(CoffeeDecorator):
    def cost(self):
        return self._coffee.cost() + 2

    def description(self):
        return self._coffee.description() + ", Milk"


class SugarDecorator(CoffeeDecorator):
    def cost(self):
        return self._coffee.cost() + 1

    def description(self):
        return self._coffee.description() + ", Sugar"


if __name__ == "__main__":
    simple_coffee = SimpleCoffee()
    print(f"{simple_coffee.description()} costs {simple_coffee.cost()}")

    milk_coffee = MilkDecorator(simple_coffee)
    print(f"{milk_coffee.description()} costs {milk_coffee.cost()}")

    sugar_milk_coffee = SugarDecorator(milk_coffee)
    print(f"{sugar_milk_coffee.description()} costs {sugar_milk_coffee.cost()}")
