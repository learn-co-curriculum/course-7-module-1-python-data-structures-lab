# Student Data Management System

## Introduction

A simple Python project demonstrating how to use Python data structures and comprehensions to manage student records.

The project stores student information, filters students by major, displays student records, identifies unique majors, and generates student records efficiently.

## Features

- **Lists and tuples:** Store student records as tuples inside a list.
- **Dictionary comprehension:** Create a dictionary that maps student IDs to their records.
- **List comprehension:** Filter students by major, without case sensitivity.
- **Set comprehension:** Find all unique student majors.
- **Generator expressions:** Generate matching student records lazily.
- **Data processing:** Format and display student information.

## Project Structure

```text
course-7-module-1-python-data-structures-lab/
│
├── lib/
│   ├── student_data.py
│   ├── filters.py
│   ├── data_processing.py
│   ├── set_operations.py
│   └── data_generator.py
│
├── testing/
├── README.md
└── Pipfile
```

## Setup Instructions

### 1. Clone the repository

```bash
git clone https://github.com/SeannMG/course-7-module-1-python-data-structures-lab.git
cd course-7-module-1-python-data-structures-lab
```

### 2. Install dependencies

```bash
pipenv install
```

### 3. Activate the virtual environment

```bash
pipenv shell
```

## Usage

Import the required functions and student records from the `lib` package.

```python
from lib.student_data import students, students_by_id
from lib.filters import filter_students_by_major
from lib.data_processing import display_students
from lib.set_operations import unique_majors
from lib.data_generator import student_generator
```

### Filter students

```python
math_students = filter_students_by_major(students, "Mathematics")
print(math_students)
```

### Retrieve a student using their ID

```python
print(students_by_id.get(101))
```

### Display students

```python
display_students(students)
```

### Find unique majors

```python
print(unique_majors(students))
```

### Generate students by major

```python
math_students = student_generator(students, "Mathematics")

for student in math_students:
    print(student)
```

## Running Tests

Run the automated test suite using:

```bash
pytest -x
```

## Learning Outcomes

This project demonstrates practical use of:

- Lists and tuples
- Dictionaries and dictionary comprehensions
- List comprehensions
- Set comprehensions and set operations
- Generator expressions
- Modular Python programming
- Automated testing with pytest