# This module contains functions for filtering student data.
def filter_students_by_major(student_list, major):
    """
    Returned a filtered list of students by major using a list comprehension.
    """
    filtered_students = [
        student for student in student_list
        if student[2].lower() == major.lower()
    ]

    return filtered_students
