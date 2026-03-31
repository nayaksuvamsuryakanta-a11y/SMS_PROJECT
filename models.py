import hashlib
from datetime import datetime

class Student:
    """
    Represents a student record.
    """
    def __init__(self, roll_no, name, marks):
        self.roll_no = roll_no
        self.name = name
        self.marks = marks
        self.timestamp = datetime.now().isoformat()

    def to_dict(self):
        """Converts object to dictionary for JSON storage."""
        return self.__dict__

    @staticmethod
    def from_dict(data):
        """Creates object from dictionary."""
        s = Student(data['roll_no'], data['name'], data['marks'])
        s.timestamp = data.get('timestamp', datetime.now().isoformat())
        return s

class Admin:
    """
    Handles admin authentication.
    """
    def __init__(self, username, password):
        self.username = username
        # Hashing password for security best practices
        self.password_hash = hashlib.sha256(password.encode()).hexdigest()

    def verify(self, password):
        """Verifies input password against stored hash."""
        return self.password_hash == hashlib.sha256(password.encode()).hexdigest()