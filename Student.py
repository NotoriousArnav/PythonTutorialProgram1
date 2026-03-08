# Student Grade Evaluator
# # It will make a Student Object and Provide Methods to allow Developer and Evaluator to evaluate the marks of a Student.

class Student:
    def __init__(self, name:str , year:int, roll_number:int , **kwargs):
        self.name:str = name # Type Annotation
        self.year:int = year
        self.roll_number:int = roll_number
        self.subjects:dict = kwargs.copy()
        self.subjects_len = len(kwargs)

    def evaluatePercentage(self):
        values = sum(self.subjects.values())/self.subjects_len
        return values

    def evaluateGrade(self, subject_key):
        subject_value = self.subjects[subject_key]
        grade = None
        if subject_value >= 90:
            grade = 'A+'
        elif subject_value >= 80:
            grade = 'A'
        elif subject_value >= 70:
            grade = 'B'
        elif subject_value >= 60:
            grade = 'C'
        elif subject_value >= 50:
            grade = 'D'
        elif subject_value >= 40:
            grade = 'E'
        else:
            grade = 'F'
        return grade

    def evaluateGrades(self):
        evaluated_grades = {}
        for key in self.subjects.keys():
            evaluated_grades[key] = self.evaluateGrade(key)
        return evaluated_grades


