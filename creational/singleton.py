"""
The Singleton method or Singleton Design pattern is one of the simplest design patterns.
It ensures a class only has one instance, and provides a global point of access to it.
Below is when to use Singleton Method:

There must be exactly one instance of a class, and it must be accessible to clients from
a well-known access point.
When the sole instance should be extensible by subclassing, and clients should be able to
use an extended instance without modifying their code.
"""


class Singleton:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance


if __name__ == "__main__":
    s1 = Singleton()
    s2 = Singleton()
    print(s1 is s2)
