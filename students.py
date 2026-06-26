
students = [
    {"name": "Alice", "grades": [85, 92, 78, 90, 88]},
    {"name": "Bob", "grades": [70, 65, 80, 75, 60]},
    {"name": "Charlie", "grades": [95, 98, 92, 97, 99]},
    {"name": "Diana", "grades": [55, 60, 58, 62, 70]},
    {"name": "Eve", "grades": [88, 91, 85, 93, 87]},
]

class Student:
    def __init__(self, name: str, grades: list[int], avg_grade: float):
        self.name = name
        self.grades = grades
        self.avg_grade = avg_grade

def get_avg_grade(grades: list[int]) -> float:
    return round(sum(grades) / len(grades), 1)

def get_students_avg_grade() -> list[Student]:
    return [Student(s["name"], s["grades"], get_avg_grade(s["grades"])) for s in students]

all_students = get_students_avg_grade()

def print_all_students_avg_grade():
    for student in all_students:
        print(f"{student.name}: {student.avg_grade}")

def print_students(students: list[Student]):
    for student in students:
        print(f"name: {student.name}, grades: {student.grades}, average grade: {student.avg_grade}")

def find_best_student(students: list[Student]) -> Student:
    return max(students, key = lambda student: student.avg_grade)

def filter_students_by_avg_grade(students: list[Student], avg_grade: float) -> list[Student]:
    return [student for student in students if student.avg_grade > avg_grade]

def get_unique_grades(students: list[Student]) -> set[int]:
    return {grade for student in students for grade in student.grades}

def get_students_dict(students: list[Student]) -> dict[str, float]:
    return {student.name: student.avg_grade for student in students}