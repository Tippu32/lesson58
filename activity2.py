#student details using inheritance
class Student:
    def __init__(self, name, age, grade):
        self.name = name
        self.age = age
        self.grade = grade

    def display(self):
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")
        print(f"Grade: {self.grade}")
class ScienceStudent(Student):
    def __init__(self, name, age, grade, science_subject):
        super().__init__(name, age, grade)
        self.science_subject = science_subject

    def display(self):
        super().display()
        print(f"Science Subject: {self.science_subject}")
class ArtsStudent(Student):
    def __init__(self, name, age, grade, arts_subject):
        super().__init__(name, age, grade)
        self.arts_subject = arts_subject

    def display(self):
        super().display()
        print(f"Arts Subject: {self.arts_subject}")
# Create instances of ScienceStudent and ArtsStudent
science_student = ScienceStudent("Charlie", 20, "A", "Physics")
arts_student = ArtsStudent("Diana", 22, "B", "History")
# Display details of ScienceStudent and ArtsStudent
print("Science Student Details:")
science_student.display()
print("\nArts Student Details:")
arts_student.display()
