import json
import os

DATA_FILE = 'data/students.json'

def ensure_file_exists():
    """Ensures the data directory and file exist."""
    if not os.path.exists('data'):
        os.makedirs('data')
    if not os.path.exists(DATA_FILE):
        with open(DATA_FILE, 'w') as f:
            json.dump([], f)

def load_students():
    """
    Loads student records from JSON.
    Returns: List of Student dictionaries.
    """
    try:
        ensure_file_exists()
        with open(DATA_FILE, 'r') as f:
            return json.load(f)
    except (json.JSONDecodeError, FileNotFoundError) as e:
        print(f"Error loading  {e}")
        return []

def save_students(students):
    """
    Saves student records to JSON.
    Args: students (list): List of student dictionaries.
    """
    try:
        ensure_file_exists()
        with open(DATA_FILE, 'w') as f:
            json.dump(students, f, indent=4)
        return True
    except IOError as e:
        print(f"Error saving  {e}")
        return False