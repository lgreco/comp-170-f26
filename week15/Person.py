from abc import ABC, abstractmethod

class Person(ABC):

    _INITIAL_ID = 1000  # Class variable to keep track of the next available ID
    _id_counter = _INITIAL_ID  # Initialize the ID counter

    def __init__(self, name: str, age: int):
        self.name = name
        self.age = age
        self.id = Person._id_counter  # Assign the current ID to the instance
        Person._id_counter += 1  # Increment the ID counter for the next instance

