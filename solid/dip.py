"""
Dependency Inversion Principle
The Dependency Inversion Principle (DIP) is a principle in object-oriented design that states
that "High-level modules should not depend on low-level modules. Both should depend on abstractions".
means "Big parts of your program should not directly depend on small, detailed parts. Instead, both
should depend on general ideas (interfaces)". Additionally, abstractions should not depend on details.
Details should depend on abstractions(Details should follow the rules).
"""

from abc import ABC, abstractmethod


class Database(ABC):
    @abstractmethod
    def connect(self):
        pass


class MySQLDatabase(Database):
    def connect(self):
        return "Connected to MySQL"


class PostgreSQLDatabase(Database):
    def connect(self):
        return "Connected to PostgreSQL"


class UserService:
    def __init__(self, db: Database):
        self.db = db

    def get_users(self):
        return self.db.connect()


if __name__ == "__main__":
    mysql_db = MySQLDatabase()
    service = UserService(mysql_db)

    print(service.get_users())
