# This is the class that matches one student to one course and one professor at a time. It is a simple implementation of a registration system.
#
# Registration is a TRANSACTION: an exchange between parties. It sits in
# the middle of the entity relationship diagram and links the other
# entities.
#
#     Student ──────<  Registration  >────── Course
#                           ^
#                           |
#                       Professor
#
# Why a professor, and not just a student and a course?
#   At a small college where every course has one instructor, student +
#   course would be enough. At a large university like Loyola, COMP 170
#   has several sections, each taught by a different professor, so the
#   registration must say WHICH professor's section the student took.
#   This is a design decision we make with the client.
#
# Why store IDs instead of whole objects?
#   A Student object is like the student's entire paper folder. A
#   registration only needs to know WHO, so it stores the short unique
#   IDs. That saves memory: thousands of students, hundreds of professors
#   and thousands of courses do not all need to be loaded into RAM, and
#   RAM is not unlimited.
#
# What else makes the transaction meaningful? Think of a transcript:
#   * grade         -> the most important thing about taking a course
#   * credits       -> how much the course counts
#   * semester/year -> the TIMESTAMP: WHEN the transaction happened.
#                      Every transaction needs one, the way a phone log
#                      records "call from Anthony, Wednesday 8 a.m." and a
#                      credit card statement dates every charge.
#   (Room and meeting time are details of a section, not something we
#    keep on a transcript. GPA is not stored here either, because it is
#    computed from ALL of a student's registrations.)
#
# Example of one record:
#     r = Registration(student_id=1001, course_id=..., professor_id=1000)
#     r.semester = "Fall"
#     r.year = 2026
#     r.credits = 3
#     r.grade = "A"
#   Reads as: student 1001 took this course with professor 1000 in
#   Fall 2026 for 3 credits and earned an A.
from Course import Course


class Registration:
    def __init__(self, student_id: int, course_id:int, professor_id: int):
        self.student_id = student_id      # WHO is taking the course   (Student.id)
        self.course_id = course_id        # WHICH course               (Course.code)
        self.professor_id = professor_id  # WHICH section / instructor (Professor.id)
        self.grade = None  # Grade is initially None, can be set later
        self.credits = 0  # Credits are initially 0, can be set later
        self.semester = None  # Semester is initially None, can be set later
        self.year = None  # Year is initially None, can be set later
        # semester + year together form the timestamp of this transaction.

    def __str__(self) -> str:
        """Return a readable, transcript-style line for this registration.

        A registration stores only IDs, so this shows IDs and not names.
        To show names, we would look up each ID in the list of students,
        courses and professors, just as a database joins tables.

        Example:
            "Student 1001 | Course COMP 170 | Professor 1000 | Fall 2026 | 3 credits | grade A"
        """
        # Until the semester, year and grade are set they are None, so we
        # show a placeholder instead of printing the word "None".
        when = f"{self.semester} {self.year}" if self.semester and self.year else "term not set"
        grade = self.grade if self.grade is not None else "no grade yet"
        return (
            f"Student {self.student_id} | Course {self.course_id} | "
            f"Professor {self.professor_id} | {when} | "
            f"{self.credits} credits | grade {grade}"
        )
