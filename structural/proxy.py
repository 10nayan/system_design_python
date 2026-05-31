"""
Proxy Design Pattern is a structural design pattern where a proxy object acts as a placeholder to control
 access to the real object. The client communicates with the proxy, which forwards requests to the real object.

Helps manage access to resource-intensive or sensitive objects without exposing internal details, and allows
adding responsibilities like security or logging without modifying the real object.
Improves performance by delaying object creation using lazy loading, ensuring resources are used only when needed.
"""


class Image:
    def display(self):
        pass


class RealImage(Image):
    def __init__(self, filename):
        self.filename = filename
        self.load_image()

    def load_image(self):
        print(f"Loading image from {self.filename}")

    def display(self):
        print(f"Displaying {self.filename}")


class ProxyImage(Image):
    def __init__(self, filename):
        self.filename = filename
        self.real_image = None

    def display(self):
        if self.real_image is None:
            self.real_image = RealImage(self.filename)
        self.real_image.display()


if __name__ == "__main__":
    proxy_image = ProxyImage("photo.jpg")
    proxy_image.display()  # Loads and displays the image
    proxy_image.display()  # Displays the image without loading again
