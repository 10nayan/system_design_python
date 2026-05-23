"""
Interface Segragation Principle
This principle applies to interfaces and is similar to the Single Responsibility Principle,
focusing on keeping interfaces specific and well-defined. It states that clients should not
be forced to depend on methods that are irrelevant to them, avoiding unnecessary dependencies.
The goal is to prevent fat interfaces by using multiple small, client-specific interfaces,
each with a clear and specific responsibility.

"""

from abc import ABC, abstractmethod


class IVegetarianMenu(ABC):
    @abstractmethod
    def getVegetarianItems(self):
        pass


class INonVegetarianMenu(ABC):
    @abstractmethod
    def getNonVegetarianItems(self):
        pass


class IDrinkMenu(ABC):
    @abstractmethod
    def getDrinkItems(self):
        pass


class VegetarianMenu(IVegetarianMenu):
    def getVegetarianItems(self):
        return ["Vegetable Curry", "Paneer Tikka", "Salad"]


class NonVegetarianMenu(INonVegetarianMenu):
    def getNonVegetarianItems(self):
        return ["Chicken Curry", "Fish Fry", "Mutton Biryani"]


class DrinkMenu(IDrinkMenu):
    def getDrinkItems(self):
        return ["Water", "Soda", "Juice"]


def displayVegetarianMenu(menu):
    print("Vegetarian Menu:")
    for item in menu.getVegetarianItems():
        print(f"- {item}")


def displayNonVegetarianMenu(menu):
    print("Non-Vegetarian Menu:")
    for item in menu.getNonVegetarianItems():
        print(f"- {item}")


def displayDrinkMenu(menu):
    print("Drink Menu:")
    for item in menu.getDrinkItems():
        print(f"- {item}")


def main():
    vegMenu = VegetarianMenu()
    nonVegMenu = NonVegetarianMenu()
    drinkMenu = DrinkMenu()

    displayVegetarianMenu(vegMenu)
    displayNonVegetarianMenu(nonVegMenu)
    displayDrinkMenu(drinkMenu)


if __name__ == "__main__":
    main()
