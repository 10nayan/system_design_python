"""
Abstract Factory pattern is almost similar to Factory Pattern and is considered as another
layer of abstraction over factory pattern. Abstract Factory patterns work around a super-factory
which creates other factories. Below is when to use Abstract Factory Method Design Pattern:

A system should be independent of how its products are created, composed, and represented.
A system should be configured with one of multiple families of products.
A family of related product objects is designed to be used together, and you need to enforce
this constraint.
You want to provide a class library of products, and you want to reveal just their interfaces,
not their implementations
"""

from abc import ABC, abstractmethod


class Button(ABC):
    @abstractmethod
    def paint(self):
        pass


class CheckBox(ABC):
    @abstractmethod
    def paint(self):
        pass


class WindowsButton(Button):
    def paint(self):
        return "Windows Button"


class WindowsCheckBox(CheckBox):
    def paint(self):
        return "Windows CheckBox"


class MacButton(Button):
    def paint(self):
        return "Mac Button"


class MacCheckBox(CheckBox):
    def paint(self):
        return "Mac CheckBox"


class GUIFactory(ABC):
    @abstractmethod
    def create_button(self):
        pass

    @abstractmethod
    def create_checkbox(self):
        pass


class WindowsFactory(GUIFactory):
    def create_button(self):
        return WindowsButton()

    def create_checkbox(self):
        return WindowsCheckBox()


class MacFactory(GUIFactory):
    def create_button(self):
        return MacButton()

    def create_checkbox(self):
        return MacCheckBox()


def render_ui(factory):
    button = factory.create_button()
    checkbox = factory.create_checkbox()
    print(button.paint(), checkbox.paint())


if __name__ == "__main__":
    mac = MacFactory()
    windows = WindowsFactory()
    render_ui(mac)
    render_ui(windows)
