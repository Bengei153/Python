"""
Logic Module - Handles all grade calculations and logic for the Grade Checker program
"""


def calculate_average(grades):
    """
    Calculate the average of all grades.
    
    Args:
        grades (list): List of grades
        
    Returns:
        float: Average of all grades rounded to 2 decimal places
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


def get_percentage_rank(average):
    """
    Get the percentage rank based on the average grade.
    
    Args:
        average (float): The average grade
        
    Returns:
        str: Percentage rank description
    """
    if average >= 90:
        return "Top 10%"
    elif average >= 80:
        return "Top 25%"
    elif average >= 70:
        return "Top 50%"
    elif average >= 60:
        return "Top 75%"
    else:
        return "Below Average"
