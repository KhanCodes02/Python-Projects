# Advanced Calculator – OOP Version

A command-line Advanced Calculator built using **Python and Object-Oriented Programming (OOP)**. This version is a redesigned implementation of Version 1, using classes and objects to organize the calculator's operations and calculation history.

## Features

- **Basic Operations**
  - Addition
  - Subtraction
  - Multiplication
  - Division

- **Advanced Operations**
  - Floor Division
  - Modulus
  - Exponentiation
  - Square Root
  - Factorial

- **Calculation History**
  - View previous calculations during the session.
  - Clear calculation history.

- **Input Validation**
  - Validates input types.
  - Handles invalid operations.
  - Handles division by zero.
  - Handles invalid square root and factorial inputs.

- **Exception Handling**
  - Uses appropriate exceptions to handle errors without unexpectedly terminating the program.

## Project Structure

```text
version-2-oop/
│
├── main.py
├── calculator.py
├── history.py
├── README.md
│
└── tests/
    └── test_calculator.py
```

## OOP Concepts Used

- **Classes and Objects:** Used to organize calculator operations and history management.
- **Methods:** Calculator operations and history features are implemented as class methods.
- **Encapsulation:** Related data and functionality are grouped inside classes.
- **Modular Programming:** The project is divided into separate files for better organization and maintainability.

## Technologies Used

- Python
- Pytest
- VS Code

## How to Run

1. Clone the repository:

```bash
git clone https://github.com/KhanCodes02/Python-Projects.git
```

2. Navigate to the OOP version folder:

```bash
cd Python-Projects/Advanced-Calculator/version-2-oop
```

3. Run the calculator:

```bash
python main.py
```

## Running Tests

To run the test suite, install pytest if it is not already installed:

```bash
pip install pytest
```

Then execute:

```bash
pytest -v
```

## Version Information

- **Version 1:** Procedural Programming
- **Version 2:** Object-Oriented Programming

## Purpose

This project was developed to strengthen Python programming fundamentals, understand the difference between procedural and object-oriented programming, and practice writing modular, reusable, and maintainable code.

---

**Part of my Python learning journey.**