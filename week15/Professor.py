from Person import Person
from abc import ABC, abstractmethod

class Professor(Person):
    def __init__(self, name: str, age: int, department: str):
        super().__init__(name, age)
        self.department = department

    @abstractmethod
    def teach(self):
        pass