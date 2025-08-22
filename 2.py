# Define the Student class
class Student:
    # Constructor to initialize name and marks
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    # Method to display student details
    def show_details(self):
        print(f"Name: {self.name}, Marks: {self.marks}")


# --- Create 3 Student objects ---
student1 = Student("Dipak", 85)
student2 = Student("Aaditya", 92)
student3 = Student("Alok", 78)

# Display details of each student
print("Student Details:")
student1.show_details()
student2.show_details()
student3.show_details()
