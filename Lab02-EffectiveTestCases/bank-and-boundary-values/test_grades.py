# Student: Min Thu Kha | Student ID: 6705140031
import pytest

from grade import letter_grade


@pytest.mark.parametrize(
    "score, expected",
    [
        (0, "F"), (59, "F"), (60, "C"), (69, "C"),
        (70, "B"), (79, "B"), (80, "A"), (100, "A"),
    ],
)
def test_grade_boundaries(score, expected):
    assert letter_grade(score) == expected


@pytest.mark.parametrize("score", [-1, 101])
def test_scores_outside_range_raise_value_error(score):
    with pytest.raises(ValueError, match="between 0 and 100"):
        letter_grade(score)


@pytest.mark.parametrize("score", ["80", 80.5, True])
def test_non_integer_scores_are_rejected(score):
    with pytest.raises(ValueError, match="integer"):
        letter_grade(score)
