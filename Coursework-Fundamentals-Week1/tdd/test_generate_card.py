# pylint: skip-file

"""Tests for the generate_card.py file"""

from generate_card import generate_card, get_score

"""Tests that the generate_card function returns the correct card"""


def test_generate_card():
    assert generate_card("H", "8") == "8H"

# TODO: Write several more tests below using different inputs for the generate_card function. You won't be able to cover them all - but try to cover the main cases.


def test_generate_card_invalid_suit():
    """Tests that the generate_card function returns an error message if the suit is invalid"""
    assert generate_card("P", "8") == "Error"


def test_generate_card_invalid_number():
    """Tests that the generate_card function returns an error message if the number is invalid"""
    assert generate_card("H", "20") == "Error"


def test_get_score_8H():
    """Tests that the get_score function returns the correct score"""
    assert get_score("8H") == 8


def test_get_score_15H():
    """Tests that the get_score function returns 0 if the card is invalid"""
    assert get_score("15H") == 0
