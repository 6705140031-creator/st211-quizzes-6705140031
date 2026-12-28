# Student: Min Thu Kha | Student ID: 6705140031
import pytest

from shipping import calculate_shipping, free_shipping_eligible


@pytest.mark.parametrize(
    "weight, express, international, expected",
    [
        (5, False, False, 10),
        (5, True, False, 15),
        (25, False, False, 65),
        (25, True, False, 90),
        (5, False, True, 35),
        (25, True, True, 115),
    ],
)
def test_shipping_cost_scenarios(weight, express, international, expected):
    assert calculate_shipping(weight, express, international) == expected


@pytest.mark.parametrize("weight", [0, -1])
def test_non_positive_weight_is_rejected(weight):
    with pytest.raises(ValueError, match="positive"):
        calculate_shipping(weight)


@pytest.mark.parametrize(
    "total, member, expected",
    [(75, False, True), (74, False, False), (50, True, True), (50, False, False), (10, True, False)],
)
def test_free_shipping_eligibility_boundaries(total, member, expected):
    assert free_shipping_eligible(total, member) is expected
