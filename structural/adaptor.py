"""
Adapter or Adapter Design Pattern also knows as wrapper. It converts the interface of a class into another
interface which clients expect. Adapter lets classes work together that couldn't otherwise because of
incompatible interfaces.

Adapter pattern is used to make an existing class compatible with a new interface without changing its source code.

You want to use an existing class, and its interface does not match the one you need.
You want to create a reusable class that cooperates with unrelated or unforeseen classes, that is, classes that
don't necessarily have compatible interfaces.
(object adapter only) you need to use several existing subclasses, but it's unpractical to adapt their interface
by subclassing every one. An object adapter can adapt the interface of its parent class.
"""

from abc import ABC, abstractmethod


class Printer(ABC):
    @abstractmethod
    def print(self, text):
        pass


class LegacyPrinter:
    def print(self, text):
        print(f"Legacy Printer: {text}")


class PrinterAdapter(Printer):
    def __init__(self, legacy_printer):
        self.legacy_printer = legacy_printer

    def print(self, text):
        self.legacy_printer.print(text)


if __name__ == "__main__":
    legacy_printer = LegacyPrinter()
    printer_adapter = PrinterAdapter(legacy_printer)
    printer_adapter.print("Hello, World!")
