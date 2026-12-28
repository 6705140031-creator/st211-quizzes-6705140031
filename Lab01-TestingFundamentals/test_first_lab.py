# Student: Min Thu Kha | Student ID: 6705140031

def test_integer_addition():
    assert 7 + 5 == 12


def test_string_normalization():
    assert "  siam university  ".strip().title() == "Siam University"


def test_list_length_and_membership():
    subjects = ["testing", "databases", "networking"]
    assert len(subjects) == 3
    assert "databases" in subjects


def test_dictionary_lookup():
    student = {"name": "Min Thu Kha", "student_id": "6705140031"}
    assert student["student_id"] == "6705140031"
