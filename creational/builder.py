"""
Builder Design Pattern is used to Separate the construction of a complex object from its
representation so that the same construction process can create different representations.
It helps in constructing a complex object step by step and the final step will return the
object. Use It when:

The algorithm for creating a complex object should be independent of the parts that make up
the object and how they're assembled.
The construction process must allow different representations for the object that's constructed.
"""


class Computer:
    def __init__(self):
        self.cpu = None
        self.ram = None
        self.storage = None
        self.gpu = None

    def specifications(self):
        print("Computer Configuration:")
        print(f"CPU: {self.cpu}")
        print(f"RAM: {self.ram}")
        print(f"Storage: {self.storage}")
        print(f"GPU: {self.gpu}")


class ComputerBuilder:
    def __init__(self):
        self.computer = Computer()

    def set_cpu(self, cpu):
        self.computer.cpu = cpu
        return self

    def set_ram(self, ram):
        self.computer.ram = ram
        return self

    def set_storage(self, storage):
        self.computer.storage = storage
        return self

    def set_gpu(self, gpu):
        self.computer.gpu = gpu
        return self

    def build(self):
        return self.computer


class Director:
    @staticmethod
    def build_gaming_pc():
        return (
            ComputerBuilder()
            .set_cpu("i7")
            .set_ram("8gb")
            .set_gpu("2gb")
            .set_storage("256gb")
            .build()
        )


if __name__ == "__main__":
    pc = Director.build_gaming_pc()
    print(pc.specifications())
