from abc import ABC, abstractmethod

# Person is the abstract base class (the "superclass") at the top of our
# entity relationship diagram. Students and professors are both people:
# each has a name and an age. Instead of writing those attributes twice,
# we write them once here and let Student and Professor inherit them.
#
#                 Person  (name, age, id)
#                /      \
#         Student        Professor
#        (+ major)       (+ department)
#
# Because Person extends ABC, it is a blueprint, not something we create
# directly. Nobody registers for a course as just "a person"; they are
# either a student or a professor.
#
# Why does Person need an id?
#   A registration should not store a whole Student object, which is like
#   carrying the student's entire paper folder (application, essay,
#   letters) to every course they sign up for. It only needs a short,
#   unique stand-in for the person: an ID, like a student ID number,
#   Social Security number, VIN or ISBN. Nobody is born with a barcode on
#   their forehead, so we make the ID up.
#
# How the IDs are made (sequential IDs):
#   The class keeps one counter that all instances share, and it holds
#   the next ID to hand out.
#
#       p1 = ...  ->  p1.id == 1000   counter becomes 1001
#       p2 = ...  ->  p2.id == 1001   counter becomes 1002
#       p3 = ...  ->  p3.id == 1002   counter becomes 1003
#
#   This is simple and good enough for our demo, but in a real system it
#   is a poor design:
#     * Sequential IDs are predictable. If you know one ID, you can guess
#       its neighbors (id + 1, id - 1, ...), and that makes it easier to
#       attack a system.
#     * Building meaning into the numbers ("1000-4999 are faculty, 5000+
#       are students") breaks once a range runs out, and only the
#       original designer remembers the rule.
#     * IDs must never be recycled, or historical records such as
#       transcripts would point to the wrong person.

class Person(ABC):

    _INITIAL_ID = 1000  # Class variable to keep track of the next available ID
    _id_counter = _INITIAL_ID  # Initialize the ID counter

    # Note: _INITIAL_ID and _id_counter are CLASS variables. They belong
    # to Person itself, not to any one object, so every Student and every
    # Professor shares the same counter. That is why we write
    # Person._id_counter below and not self._id_counter. Assigning to
    # self._id_counter would create a separate copy on that one object,
    # and the shared counter would never advance.

    def __init__(self, name: str, age: int):
        self.name = name  # e.g. "Leo"
        self.age = age    # e.g. 59
        self.id = Person._id_counter  # Assign the current ID to the instance
        Person._id_counter += 1  # Increment the ID counter for the next instance

    def __str__(self) -> str:
        """Return a readable description of the person.

        Python calls __str__ automatically from print(p) and str(p).
        Subclasses build on this one with super().__str__() and add only
        their own details, so the shared part is written once, here.

        Example:
            "Leo (id 1000), age 59"
        """
        # The id comes first: it is what tells two people with the same
        # name apart.
        return f"{self.name} (id {self.id}), age {self.age}"
