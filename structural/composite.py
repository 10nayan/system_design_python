"""
The Composite Design Pattern is a structural pattern that organizes objects into tree structures,
allowing clients to treat individual objects and groups of objects uniformly.
"""

from abc import ABC, abstractmethod


class Task(ABC):
    @abstractmethod
    def get_title(self):
        pass

    @abstractmethod
    def set_title(self, title):
        pass

    @abstractmethod
    def display(self):
        pass


class SimpleTask(Task):
    def __init__(self, title):
        self._title = title

    def get_title(self):
        return self._title

    def set_title(self, title):
        self._title = title

    def display(self):
        print(f"Task: {self._title}")


class CompositeTask(Task):
    def __init__(self, title):
        self._title = title
        self._subtasks = []

    def get_title(self):
        return self._title

    def set_title(self, title):
        self._title = title

    def add_subtask(self, task):
        self._subtasks.append(task)

    def display(self):
        print(f"Composite Task: {self._title}")
        for subtask in self._subtasks:
            subtask.display()


if __name__ == "__main__":
    main_task = CompositeTask("Main Task")
    sub_task1 = SimpleTask("Sub Task 1")
    sub_task2 = SimpleTask("Sub Task 2")

    main_task.add_subtask(sub_task1)
    main_task.add_subtask(sub_task2)

    main_task.display()
