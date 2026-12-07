class Student:
    """Stores information about one student."""

    def __init__(self, student_id, name, grade):
        self.student_id = student_id
        self.name = name
        self.grade = grade

    def to_dict(self):
        """Convert the student object into a dictionary for JSON storage."""
        return {
            "student_id": self.student_id,
            "name": self.name,
            "grade": self.grade
        }

    @staticmethod
    def from_dict(data):
        """Create a Student object from a dictionary."""
        return Student(
            data["student_id"],
            data["name"],
            data["grade"]
        )
