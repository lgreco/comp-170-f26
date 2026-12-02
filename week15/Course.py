# A Course is the third entity that takes part in a registration, along
# with students and professors. Its definition is very simple: a name and
# a code.
#
#     comp170 = Course("Introduction to Programming", "COMP 170")
#     comp170.name  -> "Introduction to Programming"
#     comp170.code  -> "COMP 170"
#
# Crow's foot (one-to-many): one course has MANY registrations (many
# students in it), and a large course like COMP 170 may have several
# sections, each taught by a different professor.
#
#     Course ──────<  Registration

class Course:
    def __init__(self, name: str, code: str):
        self.name = name
        self.code = code  # serve as unique identifier for the course
        # The code works as a natural, made-up ID: no two courses in the
        # catalog share "COMP 170". A Registration can store this short
        # code instead of the whole Course object.

    def __str__(self) -> str:
        """Return a readable description of the course.

        Example:
            "COMP 170: Introduction to Programming"
        """
        # Code first, the way a course catalog lists it.
        return f"{self.code}: {self.name}"
