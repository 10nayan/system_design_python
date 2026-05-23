"""
Single Responsibility Principle
This principle states that "A class should have only one reason to change"
which means every class should have a single responsibility or single job or single purpose.
In other words, a class should have only one job or purpose within the software system.
https://www.geeksforgeeks.org/system-design/solid-principle-in-programming-understand-with-real-life-examples/
"""


class BreadBaker:
    def bake_bread(self):
        print("Baking the bread..")


class InventoryManager:
    def manage_inventory(self):
        print("Manageing inventory")


class OrderSupplier:
    def supply_order(self):
        print("Supplying the order")


class CustomerService:
    def service_customer(self):
        print("Servicing the customer")


if __name__ == "__main__":
    baker = BreadBaker()
    inventory_manager = InventoryManager()
    order_supplier = OrderSupplier()
    customer_service = CustomerService()

    # Each class focuses on its specific responsibility
    baker.bake_bread()
    inventory_manager.manage_inventory()
    order_supplier.supply_order()
    customer_service.service_customer()
