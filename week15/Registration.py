# This is the class that matches one student to one course and one professor at a time. It is a simple implementation of a registration system.
from week15.Course import Course


class Registration:
    def __init__(self, student_id: int, course_id:int, professor_id: int):
        self.student_id = student_id
        self.course_id = course_id    
        self.professor_id = professor_id
        self.grade = None  # Grade is initially None, can be set later
        self.credits = 0  # Credits are initially 0, can be set later
        self.semester = None  # Semester is initially None, can be set later
        self.year = None  # Year is initially None, can be set later