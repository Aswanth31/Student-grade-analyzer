def get_grade(percentage):
    """Return a letter grade based on percentage."""
    if percentage >= 90:
        return "A+"
    elif percentage >= 80:
        return "A"
    elif percentage >= 70:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 50:
        return "D"
    else:
        return "F"


def analyze_student(student_name, roll_number, marks):
    """
    Analyze a student's marks.
    A student must score at least 35 in every subject to pass.
    """
    total = sum(marks.values())
    subject_count = len(marks)
    average = total / subject_count if subject_count else 0
    percentage = (total / (subject_count * 100)) * 100 if subject_count else 0

    failed_subjects = [
        subject for subject, mark in marks.items() if mark < 35
    ]
    passed = len(failed_subjects) == 0

    return {
        "student_name": student_name,
        "roll_number": roll_number,
        "marks": marks,
        "total": total,
        "maximum": subject_count * 100,
        "average": average,
        "percentage": percentage,
        "grade": get_grade(percentage) if passed else "F",
        "result": "PASS" if passed else "FAIL",
        "failed_subjects": failed_subjects,
    }
