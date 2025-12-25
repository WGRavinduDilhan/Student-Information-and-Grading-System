import os

# 1. == Custom Exception Classes ==
# Exception raised when an invalid mark is encountered.
class InvalidMarkError(Exception):
    def __init__(self, mark, subject):
        self.message = f"Invalid mark '{mark}' for {subject}. Must be between 0 and 100."
        super().__init__(self.message)


# Exception raised when a student record is not found.
class StudentNotFoundError(Exception):
    def __init__(self, student_id):
        self.message = f"Student with ID '{student_id}' not found."
        super().__init__(self.message)



# 2. == Validation Functions ==
# Validates student ID format using assert.
def validate_student_id(student_id):
     
    # format assumption: ID must start with CT followed by 7 digits (9 chars total)
    try:
        assert len(student_id) == 9, "Student ID must be 9 characters long."   # Use assert statement to validate student ID format
        assert student_id.startswith('CT'), "Student ID must start with 'CT'."
        assert student_id[2:].isdigit(), "Student ID must have 7 digits after the prefix."
        return True
    except AssertionError as e:
        print(f"Validation Error: {e}")
        return False


# Validates marks for a subject.
def calculate_grade(average_mark):
    """Returns a letter grade based on average mark."""
    if average_mark >= 75: return 'A'
    elif average_mark >= 65: return 'B'
    elif average_mark >= 50: return 'C'
    elif average_mark >= 35: return 'S'
    else: return 'F'


# 3. == File Handling Operations ==
# Appends a new student record to the text file.
FILENAME = "students.txt"
def add_student_record(student_id, name, marks):
    
    record = f"{student_id},{name},{marks[0]},{marks[1]},{marks[2]}\n" # Format: StudentID, StudentName, MathMarks, ScienceMarks, EnglishMarks
    
    with open(FILENAME, "a") as file:  # Using context manager 'with'
        file.write(record)



# Reads all lines from the file and returns a list of dictionaries.
def read_all_students():
    students = []
    try:
        with open(FILENAME, "r") as file:
            for line in file:
                parts = line.strip().split(',')
                if len(parts) == 5:
                    students.append({
                        "id": parts[0],
                        "name": parts[1],
                        "marks": [int(parts[2]), int(parts[3]), int(parts[4])],
                        "total": int(parts[2]) + int(parts[3]) + int(parts[4])
                    })
    except FileNotFoundError:
        # Requirement: Handle FileNotFoundError 
        print("Notice: No records found (students.txt does not exist yet).")
    return students



# 4. == Recursive Function ==
# Calculates sum of a list recursively.
def recursive_sum(numbers):
    if not numbers:
        return 0
    return numbers[0] + recursive_sum(numbers[1:])

def calculate_class_average_recursive(students):
    """Calculates the average total score of the whole class recursively."""
    if not students:
        return 0
    
    # Extract all total marks into a list
    all_totals = [s['total'] for s in students]
    total_sum = recursive_sum(all_totals)
    return total_sum / len(students)   # This gives the average Total Marks per student