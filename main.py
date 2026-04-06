# Base class
class Student:
    def __init__(self, name, grade, age):
        self.name = name
        self.grade = grade
        self.age = age

    def display(self):
        print(f"Student Name: {self.name}")
        print(f"Grade: {self.grade}")
        print(f"Age: {self.age}")


# Derived class
class School(Student):
    def __init__(self, name, grade, age, school_name):
        super().__init__(name, grade, age)  # Call constructor of Student
        self.school_name = school_name

    def SchoolStudentDisplay(self):
        print(f"School Name: {self.school_name}")
        print(f"Student Name: {self.name}")
        print(f"Grade: {self.grade}")
        print(f"Age: {self.age}")


# Example usage:

# Create object of Student
student1 = Student("Vaidehi", "A", 20)
print("Displaying Student Info:")
student1.display()

print("\n----------------------\n")

# Create object of School
school_student1 = School("Vaidehi", "A", 20, "Greenwood High")
print("Displaying School Student Info:")
school_student1.SchoolStudentDisplay()