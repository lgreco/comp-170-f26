from Person import Person

# A Professor IS A Person (inheritance). In the diagram, this is the line
# from Professor up to Person.
#
# A professor gets name, age and id from Person. The one thing that sets
# a professor apart is a department affiliation (e.g. "Computer
# Science"). Students have majors, but they are not affiliated with a
# department the way faculty are.
#
# Crow's foot (one-to-many): one professor may teach MANY courses (and
# sections) in a semester, so one Professor can appear in many
# Registration records.
#
#     Professor ──────<  Registration
#
# Example:
#     leo = Professor("Leo", 59, "Computer Science")
#     leo.id          -> e.g. 1000 (from the shared Person counter)
#     leo.department  -> "Computer Science"

class Professor(Person):
    def __init__(self, name: str, age: int, department: str):
        super().__init__(name, age)  # let Person set name, age and the unique id
        self.department = department  # what is specific to a professor

    def __str__(self) -> str:
        """Return a readable description of the professor.

        Reuses Person.__str__ for name, id and age, then adds the
        department, the one thing that is specific to a professor.

        Example:
            "Professor Leo (id 1000), age 59, Computer Science"
        """
        # super().__str__() gives us "Leo (id 1000), age 59"; we put a
        # title in front and the department at the end.
        return f"Professor {super().__str__()}, {self.department}"
