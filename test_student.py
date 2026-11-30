from student import get_student_details

def test_student_details():
    result = get_student_details("Rahul", "1RV21CS001", "RVCE", "Bengaluru")
    assert result["name"] == "Rahul"
    assert result["usn"] == "1RV21CS001"
    assert result["college"] == "RVCE"
    assert result["city"] == "Bengaluru"
    assert result["email"] == "rahul@example.com"
