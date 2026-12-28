# Student: Min Thu Kha | Student ID: 6705140031
def test_list_equality():
    assert ["red", "blue", "green"] == ["red", "blue", "green"]


def test_list_contents_without_order_dependency():
    actual = ["green", "red", "blue"]
    assert sorted(actual) == ["blue", "green", "red"]


def test_dictionary_equality_is_key_order_independent():
    actual = {"student_id": "6705140031", "name": "Min Thu Kha"}
    expected = {"name": "Min Thu Kha", "student_id": "6705140031"}
    assert actual == expected


def test_set_intersection():
    assert {2, 4, 6} & {4, 6, 8} == {4, 6}
