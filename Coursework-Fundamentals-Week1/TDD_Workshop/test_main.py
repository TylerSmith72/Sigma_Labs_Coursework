"""Tests for the functions."""

from main import is_valid_square, count_words

"""
Scenarios (normal, extreme, erroneous)

Normal:
- Returns True on valid input
- Returns False on valid but incorrect input

- Not actually a list of ints
- Returns True if has four values
- Empty input
- Returns False if not valid
- Return True if valid
"""


def test_is_valid_square_valid_true_input():
    assert is_valid_square([1, 1, 1, 1])


def test_is_valid_square_valid_false_input():
    assert is_valid_square([1, 3, 17, 1]) == False


def test_is_valid_square_valid_false_input_2():
    assert is_valid_square([0, 0, 0, 0]) == False


def test_is_valid_square_valid_false_input_3():
    assert is_valid_square([0, 0, 0, 0, 5]) == False


def test_is_valid_square_valid_false_input_4():
    assert is_valid_square([1, 1, 1, 1, "1"]) == False


def test_count_words_valid_true_input():
    assert count_words("Hello, my name is Tyler.") == 5


def test_count_words_valid_false_input():
    assert count_words(1) == TypeError


def test_count_words_valid_false_input_2():
    assert count_words(["Hi", "I'm", "Tyler"]) == TypeError


def test_count_words_valid_false_input_3():
    assert count_words("Hello, , my name is Tyler") == 5
