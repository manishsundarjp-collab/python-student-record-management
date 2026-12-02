# Student Record Management System

## Overview
The Student Record Management System is a Python command-line application that helps manage student information and academic results.

It allows users to add, view, search, update and delete student records. It can also calculate student totals, averages, grades and identify the class topper.

## Features
- Add new student records
- View all student records
- Search students using their ID
- Update student information and marks
- Delete student records
- Calculate total and average marks
- Assign grades based on average marks
- Display the class topper
- Store records permanently using JSON

## Technologies Used
- Python
- JSON
- File Handling
- Exception Handling

## Concepts Practised
- Dictionaries and nested dictionaries
- Lists
- For and while loops
- Conditional statements
- Exception handling (`try` and `except`)
- Built-in functions (`sum()` and `len()`)
- Reading and writing JSON files

## Project Structure
```text
python-student-record-management/
│
├── student_management.py
├── student_records.json
└── README.md
```

## How to Run

1. Install Python on your computer.
2. Clone or download this repository.
3. Open the project folder in VS Code.
4. Run the following command:

```bash
python student_management.py
```

5. Follow the menu displayed in the terminal.

## Data Storage
Student records are stored in `student_records.json`. This allows the application to retain records even after the program is closed.

## Future Improvements
- Validate marks between 0 and 100
- Add better input validation
- Use functions to organize the code
- Add sorting and filtering options
- Introduce a graphical user interface

## Author
Created as part of my Python programming learning journey.

## Project Status
Completed – Version 1.0
