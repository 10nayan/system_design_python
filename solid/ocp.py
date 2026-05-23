"""
Open Closed Principle
This principle states that "Software entities (classes, modules, functions, etc.) should be open for extension,
but closed for modification" which means you should be able to extend a class behavior, without modifying it.
"""

from abc import ABC, abstractmethod


class PaymentProcessor(ABC):
    @abstractmethod
    def process_payment(self, amount):
        pass


class CreditCardPaymentProcessor(PaymentProcessor):
    def process_payment(self, amount):
        print(f"Processing payment of {amount} using credit card")


class UPIPaymentProcessor(PaymentProcessor):
    def process_payment(self, amount):
        print(f"Processing payment of {amount} using UPI")


if __name__ == "__main__":
    upi_payment_processor = UPIPaymentProcessor()
    upi_payment_processor.process_payment(100)
