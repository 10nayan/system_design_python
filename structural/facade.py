"""
The Facade Design Pattern is a structural pattern that provides a simple and unified interface to a complex subsystem.
It hides the internal complexity of the system, making it easier to use and maintain.

Structuring a system into subsystems helps reduce overall complexity and improves organization. A common design goal
is to minimize communication and dependencies between these subsystems.
The Facade Pattern achieves this by introducing a facade object that acts as a single entry point, providing a simplified
interface to the underlying subsystem functionality.
"""


class CPU:
    def freeze(self):
        print("Freezing CPU")

    def jump(self, position):
        print(f"Jumping to {position}")

    def execute(self):
        print("Executing instructions")


class Memory:
    def load(self, position, data):
        print(f"Loading data from {position} to memory")


class HardDrive:
    def read(self, lba, size):
        print(f"Reading {size} bytes from LBA {lba}")


class ComputerFacade:
    def __init__(self):
        self.cpu = CPU()
        self.memory = Memory()
        self.hard_drive = HardDrive()

    def start_computer(self):
        self.cpu.freeze()
        self.memory.load(0, "OS")
        self.cpu.jump(0)
        self.cpu.execute()


if __name__ == "__main__":
    computer = ComputerFacade()
    computer.start_computer()
