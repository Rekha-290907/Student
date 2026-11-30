from student import get_student_details

def test_details():
    assert get_student_details("Raj", "1RV23", "RVCE", "Blr", "raj@mail.com") == "Raj 1RV23 RVCE Blr raj@mail.com"
