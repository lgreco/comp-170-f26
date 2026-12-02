from Person import Person

# A Student IS A Person (inheritance). Like a professor, a student has a
# name, an age and a unique id, all inherited from Person. What sets a
# student apart is a major (and maybe a minor later).
#
# Crow's foot (one-to-many): one student may register for zero, one or
# MANY courses in a semester, so one Student can appear in many
# Registration records.
#
#     Student ──────<  Registration
#
# Example:
#     ali = Student("Ali", 19, "Computer Science")
#     ali.id     -> e.g. 1001 (the next number from the shared counter)
#     ali.major  -> "Computer Science"
#
# A registration records ali.id, not the whole ali object: the ID is the
# short "abstract representation" of the student.

class Student(Person):
    def __init__(self, name: str, age: int, major: str):
        super().__init__(name, age)  # let Person set name, age and the unique id
        self.major = major  # what is specific to a student

    def __str__(self) -> str:
        """Return a readable description of the student.

        Reuses Person.__str__ for name, id and age, then adds the major,
        the one thing that is specific to a student.

        Example:
            "Student Ali (id 1001), age 19, majoring in Computer Science"
        """
        # Same pattern as Professor: let the superclass describe the
        # person, and add only what this subclass knows.
        return f"Student {super().__str__()}, majoring in {self.major}"
