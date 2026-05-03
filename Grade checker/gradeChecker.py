"""
Grade Checker Program
A Python program to calculate and display student grades with a modular structure.
"""


def get_student_info():
    """
    Get student name and number of subjects from user input.
    
    Returns:
        tuple: (student_name, num_subjects)
    """
    print("\n=== Grade Checker Program ===")
    name = input("Enter student name: ").strip()
    
    while True:
        try:
            num_subjects = int(input("Enter number of subjects: "))
            if num_subjects > 0:
                break
            else:
                print("Number of subjects must be greater than 0.")
        except ValueError:
            print("Invalid input. Please enter a valid number.")
    
    return name, num_subjects


def get_grades(num_subjects):
    """
    Get grades for each subject from user input.
    
    Args:
        num_subjects (int): Number of subjects to input grades for
        
    Returns:
        list: List of grades (floats) for each subject
    """
    grades = []
    print("\n--- Enter Grades (0-100) ---")
    
    for i in range(num_subjects):
        while True:
            try:
                grade = float(input(f"Enter grade for subject {i + 1}: "))
                if 0 <= grade <= 100:
                    grades.append(grade)
                    break
                else:
                    print("Grade must be between 0 and 100.")
            except ValueError:
                print("Invalid input. Please enter a valid number.")
    
    return grades


def calculate_average(grades):
    """
    Calculate the average of all grades.
    
    Args:
        grades (list): List of grades
        
    Returns:
        float: Average of all grades
    """
    if len(grades) == 0:
        return 0
    
    total = sum(grades)
    average = total / len(grades)
    return round(average, 2)


def assign_letter_grade(average):
    """
    Assign a letter grade based on the average.
    
    Args:
        average (float): The average grade
        
    Returns:
        str: Letter grade (A, B, C, D, F)
    """
    if average >= 90:
        return 'A'
    elif average >= 80:
        return 'B'
    elif average >= 70:
        return 'C'
    elif average >= 60:
        return 'D'
    else:
        return 'F'


def get_grade_status(letter_grade):
    """
    Get the status description for a letter grade.
    
    Args:
        letter_grade (str): The letter grade
        
    Returns:
        str: Status description
    """
    status_map = {
        'A': 'Excellent',
        'B': 'Good',
        'C': 'Satisfactory',
        'D': 'Needs Improvement',
        'F': 'Failing'
    }
    return status_map.get(letter_grade, 'Unknown')


def display_results(student_name, grades, average, letter_grade):
    """
    Display the final results in a formatted manner.
    
    Args:
        student_name (str): Name of the student
        grades (list): List of grades
        average (float): Average grade
        letter_grade (str): Letter grade
    """
    print("\n" + "=" * 50)
    print(f"{'GRADE REPORT':^50}")
    print("=" * 50)
    print(f"Student Name: {student_name}")
    print(f"Number of Subjects: {len(grades)}")
    print(f"\nGrades: {', '.join([str(g) for g in grades])}")
    print(f"\nAverage Grade: {average}")
    print(f"Letter Grade: {letter_grade}")
    print(f"Status: {get_grade_status(letter_grade)}")
    print("=" * 50 + "\n")


def check_another_student():
    """
    Ask user if they want to check another student's grades.
    
    Returns:
        bool: True if user wants to continue, False otherwise
    """
    while True:
        choice = input("Do you want to check another student? (yes/no): ").lower().strip()
        if choice in ['yes', 'y']:
            return True
        elif choice in ['no', 'n']:
            return False
        else:
            print("Invalid input. Please enter 'yes' or 'no'.")


def main():
    """
    Main function to orchestrate the grade checking program.
    """
    while True:
        # Get student information
        student_name, num_subjects = get_student_info()
        
        # Get grades
        grades = get_grades(num_subjects)
        
        # Calculate average
        average = calculate_average(grades)
        
        # Assign letter grade
        letter_grade = assign_letter_grade(average)
        
        # Display results
        display_results(student_name, grades, average, letter_grade)
        
        # Check if user wants to continue
        if not check_another_student():
            print("Thank you for using Grade Checker. Goodbye!")
            break


if __name__ == "__main__":
    main()
