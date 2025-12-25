import utils

# Prompts user for marks and handles validation/exceptions.
def get_valid_marks(subject_name):
    while True:
        try:
            mark_input = input(f"Enter {subject_name} Marks (0-100): ")
            mark = int(mark_input)
            
            # Requirement: Validate marks (0-100) [cite: 16]
            if mark < 0 or mark > 100:
                raise utils.InvalidMarkError(mark, subject_name)
            return mark
            
        except ValueError: # Handle ValueError for non-integer inputs
            print("Error: Invalid input. Please enter a numeric integer.")
        except utils.InvalidMarkError as e:  # Use custom exception 
            print(f"Custom Error: {e}")


def main():
    while True:
        print("\n Student Information & Grade Processing System")
        print("1. Add Student Record")
        print("2. View Student Records")
        print("3. Search Student by ID")
        print("4. Class Statistics")
        print("5. Exit")
        
        choice = input("Enter your choice (1-5): ")


        if choice == '1':
            # Add Student

            s_id = input("Enter Student ID (9 digits): ")
            if not utils.validate_student_id(s_id):
                continue
                
            # Optional: Check for duplicate ID could go here
            name = input("Enter Student Name: ")
            
            # Requirement: Manage marks for three subjects [Text Prompt]
            print(" Enter Marks for the following subjects:")
            math = get_valid_marks("Math")
            science = get_valid_marks("Science")
            english = get_valid_marks("English")
            
            utils.add_student_record(s_id, name, [math, science, english])
            print("Success: Student record saved.")


        elif choice == '2':
            # View Records

            students = utils.read_all_students()
            print(f"\n{'ID':<10} {'Name':<20} {'Math':<8} {'Sci':<8} {'Eng':<8} {'Avg':<8} {'Grade':<5}")
            print("-" * 75)
            
            for s in students:
                # Calculate average for the student
                avg = sum(s['marks']) / 3
                grade = utils.calculate_grade(avg)
                print(f"{s['id']:<10} {s['name']:<20} {s['marks'][0]:<8} {s['marks'][1]:<8} {s['marks'][2]:<8} {avg:<8.2f} {grade:<5}")


        elif choice == '3':
            # Search by ID

            search_id = input("Enter Student ID to search: ")
            students = utils.read_all_students()
            found = False
            for s in students:
                if s['id'] == search_id:
                    avg = sum(s['marks']) / 3
                    print("\nStudent Found:")
                    print(f"Name: {s['name']}")
                    print(f"Marks: Math={s['marks'][0]}, Sci={s['marks'][1]}, Eng={s['marks'][2]}")
                    print(f"Average: {avg:.2f}")
                    print(f"Grade: {utils.calculate_grade(avg)}")
                    found = True
                    break
            if not found:
                print("Student ID not found.")


        elif choice == '4':
            # Class Statistics

            students = utils.read_all_students()
            if not students:
                print("No data available to calculate statistics.")
                continue

            # Requirement: Calculate average using recursive function [cite: 24]
            class_avg_total = utils.calculate_class_average_recursive(students)

            # Convert total average to per-subject average (out of 100)
            class_avg_percent = class_avg_total / 3
            
            # Requirement: Find highest and lowest marks using lambda expressions 
            # Finding student with highest TOTAL marks
            highest_student = max(students, key=lambda x: x['total'])
            
            # Finding student with lowest TOTAL marks
            lowest_student = min(students, key=lambda x: x['total'])

            print("\n Class Statistics")
            print(f"Class Average Score (Per Student): {class_avg_percent:.2f}")
            print(f"Highest Performance: {highest_student['name']} (Total: {highest_student['total']})")
            print(f"Lowest Performance:  {lowest_student['name']} (Total: {lowest_student['total']})")


        elif choice == '5':
            print("Exiting system. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()