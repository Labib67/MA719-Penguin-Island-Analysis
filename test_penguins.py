
from functions import calculate_mean, calculate_gap


def test_mean():
    assert calculate_mean([3000, 4000, 5000]) == 4000


def test_gap():
    assert calculate_gap(5000, 3500) == 1500


def test_single_value():
    # edge case: a list with one value
    assert calculate_mean([3500]) == 3500
