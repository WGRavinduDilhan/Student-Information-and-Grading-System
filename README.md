# Student Information and Grading System

A comprehensive Python-based console application for managing student records, calculating grades, and generating class statistics with robust error handling and validation.

## 📖 Project Overview

This project is a **Student Information & Grade Processing System** designed to replace manual student record management with an automated, safe, and structured Python solution. The system stores student details, validates inputs, calculates grades based on performance, and provides analytical insights into class statistics.

## ✨ Features

### 1. **Add Student Records**
- Store student information including:
  - Student ID (9-character format: CTxxxxxxx)
  - Student Name
  - Marks for three subjects: Math, Science, and English
- Validates student ID format (must start with "CT" followed by 7 digits)
- Validates marks (must be between 0-100)
- Saves records to a text file (`students.txt`)

### 2. **View All Student Records**
- Displays all student records in a formatted table
- Shows:
  - Student ID
  - Name
  - Individual subject marks (Math, Science, English)
  - Average marks
  - Letter grade (A, B, C, S, or F)

### 3. **Search Student by ID**
- Search for a specific student using their ID
- Displays detailed information:
  - Student name
  - Individual subject marks
  - Average marks
  - Letter grade

### 4. **Class Statistics**
- Calculates and displays:
  - **Class average score** (using recursive function)
  - **Highest performing student** (using lambda expression)
  - **Lowest performing student** (using lambda expression)

### 5. **Exit System**
- Safely exit the application

## 🎓 Grading System

The system uses the following grading criteria based on average marks:

| Average Mark | Grade |
|--------------|-------|
| 75 - 100     | A     |
| 65 - 74      | B     |
| 50 - 64      | C     |
| 35 - 49      | S     |
| 0 - 34       | F     |

## 🛠️ Technical Implementation

### Core Python Concepts Demonstrated

#### 1. **File Handling**
- Uses context managers (`with` statement) for safe file operations
- Appends student records to `students.txt`
- Reads and parses student data from the file
- Handles `FileNotFoundError` when no records exist

#### 2. **Custom Exception Classes**
- `InvalidMarkError`: Raised when marks are outside the valid range (0-100)
- `StudentNotFoundError`: Raised when a student ID is not found

#### 3. **Input Validation**
- **Assert Statements**: Validates student ID format
- **Try-Except Blocks**: Handles invalid inputs and exceptions
- **Custom Validation Functions**: Ensures data integrity

#### 4. **Recursive Functions**
- `recursive_sum()`: Recursively calculates the sum of a list
- `calculate_class_average_recursive()`: Calculates class average using recursion

#### 5. **Lambda Expressions**
- Used with `max()` and `min()` functions to find:
  - Highest performing student: `max(students, key=lambda x: x['total'])`
  - Lowest performing student: `min(students, key=lambda x: x['total'])`

#### 6. **Modular Design**
- **main.py**: Contains the main program logic and user interface
- **utils.py**: Contains utility functions, validation logic, and file operations
- Promotes code reusability and maintainability

## 📁 Project Structure

```
Student-Information-and-Grading-System/
│
├── main.py          # Main application entry point
├── utils.py         # Utility functions and validation logic
├── students.txt     # Student records storage (auto-generated)
└── README.md        # Project documentation
```

## 🚀 How to Run

1. Ensure Python 3.x is installed on your system
2. Navigate to the project directory:
   ```bash
   cd Student-Information-and-Grading-System
   ```
3. Run the main program:
   ```bash
   python main.py
   ```
4. Follow the on-screen menu to interact with the system

## 💡 Usage Example

### Adding a Student Record
```
Enter Student ID (9 digits): CT1234567
Enter Student Name: John Doe
Enter Math Marks (0-100): 85
Enter Science Marks (0-100): 90
Enter English Marks (0-100): 88
Success: Student record saved.
```

### Viewing Student Records
```
ID         Name                 Math     Sci      Eng      Avg      Grade
---------------------------------------------------------------------------
CT1234567  John Doe             85       90       88       87.67    A
CT2345678  Jane Smith           70       68       72       70.00    B
```

## 🔒 Error Handling

The system includes comprehensive error handling:

- **Invalid Marks**: Catches non-numeric inputs and out-of-range values
- **Invalid Student ID**: Validates format using assert statements
- **File Not Found**: Handles missing `students.txt` gracefully
- **Empty Records**: Prevents calculations on empty datasets

## 🎯 Learning Outcomes

This project demonstrates practical application of:
- File I/O operations in Python
- Exception handling and custom exceptions
- Data validation techniques
- Recursive algorithms
- Functional programming (lambda expressions)
- Modular code design
- User input handling and menu-driven programs

## 📝 Future Enhancements

Potential improvements for the system:
- Update/Edit existing student records
- Delete student records
- Export data to CSV or Excel format
- Generate graphical reports and charts
- Add more subjects
- Implement data encryption for sensitive information
- Create a GUI using Tkinter or PyQt

## 👨‍💻 Author

Developed as a mini-project for **SWST CTEC 31042 - Python Programming** course.

## 📄 License

This project is created for educational purposes.
