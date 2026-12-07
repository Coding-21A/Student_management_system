import json
from pathlib import Path
from student import Student


class StudentManager:
    """Adds, displays, searches, updates and deletes student records."""

    def __init__(self):
        # Store the JSON file inside the project's data folder.
        self.file_path = Path(__file__).parent / "data" / "students.json"
        self.file_path.parent.mkdir(exist_ok=True)
        self.students = []
        self.load_students()

    def load_students(self):
        """Load saved student records when the program starts."""
        if self.file_path.exists():
            try:
                with open(self.file_path, "r", encoding="utf-8") as file:
                    records = json.load(file)
                self.students = [Student.from_dict(item) for item in records]
            except (json.JSONDecodeError, KeyError, TypeError):
                print("Warning: The data file could not be read. Starting with an empty list.")
                self.students = []
        else:
            self.students = []

    def save_students(self):
        """Save all student records to the JSON file."""
        records = [student.to_dict() for student in self.students]
        with open(self.file_path, "w", encoding="utf-8") as file:
            json.dump(records, file, indent=4)

    def add_student(self):
        student_id = input("Enter Student ID: ").strip()

        if not student_id:
            print("Student ID cannot be empty.")
            return

        if any(s.student_id == student_id for s in self.students):
            print("This Student ID already exists.")
            return

        name = input("Enter Student Name: ").strip()
        grade = input("Enter Student Grade: ").strip()

        if not name or not grade:
            print("Name and grade cannot be empty.")
            return

        self.students.append(Student(student_id, name, grade))
        self.save_students()
        print("Student added successfully!")

    def view_students(self):
        if not self.students:
            print("No student records found.")
            return

        print("\n{:<15} {:<25} {:<15}".format("Student ID", "Name", "Grade"))
        print("-" * 55)
        for student in self.students:
            print("{:<15} {:<25} {:<15}".format(
                student.student_id, student.name, student.grade
            ))

    def search_student(self):
        student_id = input("Enter Student ID to search: ").strip()
        for student in self.students:
            if student.student_id == student_id:
                print("\nStudent found:")
                print(f"ID: {student.student_id}")
                print(f"Name: {student.name}")
                print(f"Grade: {student.grade}")
                return
        print("Student not found.")

    def update_student(self):
        student_id = input("Enter Student ID to update: ").strip()
        for student in self.students:
            if student.student_id == student_id:
                new_name = input(f"Enter new name [{student.name}]: ").strip()
                new_grade = input(f"Enter new grade [{student.grade}]: ").strip()

                if new_name:
                    student.name = new_name
                if new_grade:
                    student.grade = new_grade

                self.save_students()
                print("Student updated successfully!")
                return
        print("Student not found.")

    def delete_student(self):
        student_id = input("Enter Student ID to delete: ").strip()
        for student in self.students:
            if student.student_id == student_id:
                confirm = input(
                    f"Delete {student.name}? Type yes to confirm: "
                ).strip().lower()
                if confirm == "yes":
                    self.students.remove(student)
                    self.save_students()
                    print("Student deleted successfully!")
                else:
                    print("Delete cancelled.")
                return
        print("Student not found.")
