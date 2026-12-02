from Person import Person
from abc import ABC, abstractmethod 

class Student(Person):
    def __init__(self, name: str, age: int, major: str):
        super().__init__(name, age)
        self.major = major

    @abstractmethod
    def study(self):
        pass