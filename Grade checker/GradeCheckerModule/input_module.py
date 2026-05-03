"""
Input Module - Handles all user input for the Grade Checker program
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
