# The registration system: the place where all of our entities come
# together. This file creates the people and courses that registrations
# will connect. The registrations themselves come next.
#
# Watch the IDs. Everyone draws from the single Person counter, so the
# first person created gets 1000, the next one 1001, and so on, whether
# they are a professor or a student.
#
# Names are NOT unique. Two different students are both named "John
# Smith", and "Maria Garcia" is both a professor and a student. A name
# cannot tell them apart; their id values can. This is why a
# registration stores ids and never names.

from Professor import Professor
from Student import Student
from Course import Course


# ---------------------------------------------------------------------
# Professors (ids 1000-1002, because they are created first)
# ---------------------------------------------------------------------
professors = [
    Professor("Leo Irakliotis", 59, "Computer Science"),
    Professor("Maria Garcia", 48, "Mathematics"),
    Professor("David Chen", 41, "Computer Science"),
]

# ---------------------------------------------------------------------
# Students (ids 1003-1008, continuing from the same shared counter)
# ---------------------------------------------------------------------
students = [
    Student("John Smith", 19, "Computer Science"),
    Student("Ali Hassan", 20, "Computer Science"),
    Student("John Smith", 22, "Physics"),        # a DIFFERENT John Smith
    Student("Maria Garcia", 18, "Biology"),      # same name as a professor
    Student("Caleb Johnson", 21, "Mathematics"),
    Student("Priya Patel", 19, "Data Science"),
]

# ---------------------------------------------------------------------
# Courses (identified by their code, not their name)
# ---------------------------------------------------------------------
courses = [
    Course("Introduction to Programming", "COMP 170"),
    Course("Data Structures", "COMP 271"),
    Course("Algorithms", "COMP 363"),
    Course("Calculus I", "MATH 161"),
]


if __name__ == "__main__":
    # print() calls each object's __str__. Look at the two John Smiths
    # and the two Maria Garcias: same name, different id.
    print("Professors:")
    for professor in professors:
        print("  ", professor)

    print("Students:")
    for student in students:
        print("  ", student)

    print("Courses:")
    for course in courses:
        print("  ", course)
