"""
Factory Method Design pattern is typically helpful when it’s necessary to separate the construction
of an object from its implementation. With the use of this design pattern, objects can be produced
without having to define the exact class of object to be created. Below is when to use Factory Method
Design Pattern:

A class can't anticipate the class of objects it must create.
A class wants its subclass to specify the objects it creates.
Classes delegate responsibility to one of several helper subclasses, and you want to localize the
knowledge of which helper subclass is the delegate.
"""

from abc import ABC, abstractmethod
from enum import Enum


class PaymentProvider(Enum):
    STRIPE = 1
    PAYPAL = 2
    RAZORPAY = 3


class PaymentGateway(ABC):
    @abstractmethod
    def pay(self, amount):
        pass

    @abstractmethod
    def refund(self, amount):
        pass


class PayPalPayment(PaymentGateway):
    def pay(self, amount):
        print(f"Processing {amount} using Paypal")

    def refund(self, amount):
        print(f"Refunding {amount} using Paypal")


class StripePayment(PaymentGateway):
    def pay(self, amount):
        print(f"Processing {amount} using Stripe")

    def refund(self, amount):
        print(f"Refunding {amount} using Stripe")


class RazorpayPayment(PaymentGateway):
    def pay(self, amount):
        print(f"Processing {amount} using Razorpay")

    def refund(self, amount):
        print(f"Refunding {amount} using Razorpay")


class PaymentFactory:
    providers = {
        PaymentProvider.STRIPE: StripePayment,
        PaymentProvider.PAYPAL: PayPalPayment,
        PaymentProvider.RAZORPAY: RazorpayPayment,
    }

    @staticmethod
    def get_payment_gateway(provider):
        gateway = PaymentFactory.providers.get(provider)
        if not gateway:
            raise ValueError("Invalid provider")
        return gateway()


if __name__ == "__main__":
    provider = PaymentProvider.PAYPAL
    factory = PaymentFactory.get_payment_gateway(provider)
    factory.pay(1000)
    factory.refund(500)
