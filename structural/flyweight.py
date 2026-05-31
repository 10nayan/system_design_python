"""
The Flyweight Design Pattern is a structural design pattern used to reduce memory usage by sharing common object
data among multiple objects. It is especially useful when an application needs to create a large number of similar
objects. By reusing existing objects, it improves performance and memory efficiency.

Separates object data into intrinsic (shared) and extrinsic (unique) states, allowing common data to be reused
efficiently.
Stores shared data centrally, improving memory usage and performance in applications with many similar objects.
"""


class TreeType:
    def __init__(self, name, color, texture):
        self.name = name
        self.color = color
        self.texture = texture

    def display(self, x, y):
        print(
            f"Displaying {self.name} at ({x}, {y}) with color {self.color} and texture {self.texture}"
        )


class TreeFactory:
    _tree_types = {}

    @staticmethod
    def get_tree_type(name, color, texture):
        key = (name, color, texture)
        if key not in TreeFactory._tree_types:
            TreeFactory._tree_types[key] = TreeType(name, color, texture)
        return TreeFactory._tree_types[key]


class Tree:
    def __init__(self, x, y, tree_type):
        self.x = x
        self.y = y
        self.tree_type = tree_type

    def display(self):
        self.tree_type.display(self.x, self.y)


if __name__ == "__main__":
    tree_factory = TreeFactory()

    tree1 = Tree(10, 20, tree_factory.get_tree_type("Oak", "Green", "Rough"))
    tree2 = Tree(30, 40, tree_factory.get_tree_type("Oak", "Green", "Rough"))
    tree3 = Tree(50, 60, tree_factory.get_tree_type("Pine", "Dark Green", "Smooth"))

    tree1.display()
    tree2.display()
    tree3.display()
