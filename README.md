# Student Management System (SMS)

## Project Overview
A modular Python application to manage student records securely. This project fulfills the MID-II Assignment requirements for BCA IV Semester.

## Features Implemented
- [x] **CRUD Operations:** Add, Update, Delete, and Search student records.
- [x] **Data Storage:** Uses JSON files (`data/students.json`) for persistence.
- [x] **Sorting:** Sort records by Name (A-Z) or Marks (High-Low).
- [x] **Authentication:** Secure Admin login with password hashing.
- [x] **Reports:** Generates Topper details and Average Marks.
- [x] **Exception Handling:** Validates inputs (numeric marks, non-empty names) and handles file errors.

## Requirements
- Python 3.6 or higher
- No external libraries required (uses standard library: `json`, `hashlib`, `datetime`)

## Installation & Deployment
1. **Clone/Download:** Download this folder to your local machine.
2. **Navigate:** Open terminal/command prompt in the `sms_project` directory.
3. **Run:** Execute the command:
   ```bash
   python main.py