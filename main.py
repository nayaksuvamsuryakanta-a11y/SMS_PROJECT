from models import Student, Admin
from storage import load_students, save_students
from utils import get_int, get_non_empty_string

# Note: Ensure get_float is either imported or defined in utils.
# If not available, you can use: get_float = lambda msg: float(input(msg))
from utils import get_int as get_float

# Initialize Admin (Credentials: admin / password123)
ADMIN = Admin("admin", "password123")


def authenticate():
    """Admin login system."""
    print("\n--- Admin Login ---")
    user = input("Username: ")
    pwd = input("Password: ")
    if user == ADMIN.username and ADMIN.verify(pwd):
        print("Login Successful.")
        return True
    print("Invalid credentials.")
    return False


def add_student():
    """Add a new student record."""
    try:
        roll = get_non_empty_string("Roll No: ")
        name = get_non_empty_string("Name: ")
        marks = get_float("Marks: ")

        data = load_students()
        # Check for duplicate Roll No
        if any(s['roll_no'] == roll for s in data):
            print("Error: Roll Number already exists.")
            return

        new_student = Student(roll, name, marks)
        data.append(new_student.to_dict())

        if save_students(data):
            print("Student record added successfully.")
    except Exception as e:
        print(f"Unexpected error: {e}")


def update_student():
    """Update an existing student record."""
    roll = get_non_empty_string("Enter Roll No to update: ")
    data = load_students()
    found = False
    for s in data:
        if s['roll_no'] == roll:
            print(f"Current Name: {s['name']}, Marks: {s['marks']}")
            s['name'] = get_non_empty_string("New Name: ")
            s['marks'] = get_float("New Marks: ")
            found = True
            break

    if found:
        if save_students(data):
            print("Record updated successfully.")
    else:
        print("Record not found.")


def delete_student():
    """Delete a student record."""
    roll = get_non_empty_string("Enter Roll No to delete: ")
    data = load_students()
    initial_len = len(data)
    data = [s for s in data if s['roll_no'] != roll]

    if len(data) < initial_len:
        if save_students(data):
            print("Record deleted successfully.")
    else:
        print("Record not found.")


def search_student():
    """Search student by Name or Roll No."""
    term = input("Search Term (Name or Roll No): ").lower()
    data = load_students()
    results = [s for s in data if term in s['name'].lower() or term in s['roll_no'].lower()]

    if results:
        print(f"\nFound {len(results)} record(s):")
        for s in results:
            print(f"Roll: {s['roll_no']} | Name: {s['name']} | Marks: {s['marks']}")
    else:
        print("No records found.")


def sort_records():
    """Sort records by Name or Marks."""
    data = load_students()
    if not data:  # Fixed: Added 'data'
        print("No data to sort.")
        return

    print("Sort by: 1. Name (A-Z)  2. Marks (High-Low)")
    choice = input("Choice: ")

    if choice == '1':
        data.sort(key=lambda x: x['name'])
        print("\nSorted by Name:")
    elif choice == '2':
        data.sort(key=lambda x: x['marks'], reverse=True)
        print("\nSorted by Marks:")
    else:
        print("Invalid choice.")
        return

    for s in data:  # Fixed: Added 'data'
        print(f"{s['roll_no']} - {s['name']} ({s['marks']})")


def generate_reports():
    """Generate Topper and Average Marks report."""
    data = load_students()
    if not data:  # Fixed: Added 'data'
        print("No data available for reports.")
        return

    try:
        total_marks = sum(s['marks'] for s in data)
        avg_marks = total_marks / len(data)
        topper = max(data, key=lambda x: x['marks'])

        print("\n--- Academic Report ---")
        print(f"Total Students: {len(data)}")
        print(f"Average Marks: {avg_marks:.2f}")
        print(f"Topper: {topper['name']} (Roll: {topper['roll_no']}, Marks: {topper['marks']})")
    except Exception as e:
        print(f"Error generating report: {e}")


def main():
    """Main application loop."""
    if not authenticate():
        return

    while True:
        print("\n--- Student Management System ---")
        print("1. Add Student")
        print("2. Update Student")
        print("3. Delete Student")
        print("4. Search Student")
        print("5. Sort Records")
        print("6. Generate Reports")
        print("7. Exit")

        choice = input("Enter Choice: ")

        if choice == '1':
            add_student()
        elif choice == '2':
            update_student()
        elif choice == '3':
            delete_student()
        elif choice == '4':
            search_student()
        elif choice == '5':
            sort_records()
        elif choice == '6':
            generate_reports()
        elif choice == '7':
            print("Exiting system.")
            break
        else:
            print("Invalid option. Please try again.")


if __name__ == "__main__":
    main()
