"""
Main Module - Orchestrates the Grade Checker program
This module imports and coordinates all other modules to run the complete program.
"""

from input_module import get_student_info, get_grades, check_another_student
from logic_module import calculate_average, assign_letter_grade
from output_module import display_results, display_welcome_message, display_goodbye_message


def main():
    """
    Main function to orchestrate the grade checking program.
    Controls the flow of the application.
    """
    display_welcome_message()
    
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
            display_goodbye_message()
            break


if __name__ == "__main__":
    main()
