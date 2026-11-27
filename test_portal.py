
from student_marks_portal import calculate_grade


def test_grade_a():
    assert calculate_grade(85) == "A"


def test_grade_b():
    assert calculate_grade(75) == "B"


def test_grade_fail():
    assert calculate_grade(40) == "F"
