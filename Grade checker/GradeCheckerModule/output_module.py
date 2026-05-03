"""
Output Module - Handles all output and display for the Grade Checker program
"""

from logic_module import get_grade_status, get_percentage_rank


def display_results(student_name, grades, average, letter_grade):
    """
    Display the final results in a formatted manner.
    
    Args:
        student_name (str): Name of the student
        grades (list): List of grades
        average (float): Average grade
        letter_grade (str): Letter grade
    """
    status = get_grade_status(letter_grade)
    rank = get_percentage_rank(average)
    
    print("\n" + "=" * 60)
    print(f"{'GRADE REPORT':^60}")
    print("=" * 60)
    print(f"Student Name: {student_name}")
    print(f"Number of Subjects: {len(grades)}")
    print(f"\nIndividual Grades:")
    
    for i, grade in enumerate(grades, 1):
        print(f"  Subject {i}: {grade}")
    
    print(f"\nAverage Grade: {average}")
    print(f"Letter Grade: {letter_grade}")
    print(f"Status: {status}")
    print(f"Percentage Rank: {rank}")
    print("=" * 60 + "\n")


def display_welcome_message():
    """
    Display the welcome message at program start.
    """
    print("\n" + "*" * 60)
    print(f"{'WELCOME TO GRADE CHECKER':^60}")
    print("*" * 60)
    print("This program helps you calculate student grades and assign letter grades.")
    print("*" * 60 + "\n")


def display_goodbye_message():
    """
    Display the goodbye message at program end.
    """
    print("\n" + "*" * 60)
    print(f"{'Thank you for using Grade Checker. Goodbye!':^60}")
    print("*" * 60 + "\n")


def display_error_message(message):
    """
    Display an error message.
    
    Args:
        message (str): The error message to display
    """
    print(f"\n[ERROR] {message}")


def display_info_message(message):
    """
    Display an info message.
    
    Args:
        message (str): The info message to display
    """
    print(f"\n[INFO] {message}")
