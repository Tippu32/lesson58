#employee details using inheritance
class Employee:
    def __init__(self, name, age, salary):
        self.name = name
        self.age = age
        self.salary = salary

    def display(self):
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")
        print(f"Salary: {self.salary}")
class Manager(Employee):
    def __init__(self, name, age, salary, department):
        super().__init__(name, age, salary)
        self.department = department

    def display(self):
        super().display()
        print(f"Department: {self.department}")
class Developer(Employee):
    def __init__(self, name, age, salary, programming_language):
        super().__init__(name, age, salary)
        self.programming_language = programming_language

    def display(self):
        super().display()
        print(f"Programming Language: {self.programming_language}")
# Create instances of Manager and Developer
manager = Manager("Alice", 35, 80000, "HR")
developer = Developer("Bob", 28, 60000, "Python")
# Display details of Manager and Developer
print("Manager Details:")
manager.display()
print("\nDeveloper Details:")
developer.display()
