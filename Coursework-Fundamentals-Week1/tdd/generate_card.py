"""This file is used to generate a card for the blackjack game"""
import string


def generate_card(suit: str, number: str) -> str:
    """Generates a card based on the suit and number. (e.g. 8C) Should return an "Error" message if the suit or number is invalid."""
    suits = ["H", "C", "D", "S"]

    if suit not in suits:
        return "Error"
    if int(number) not in range(13):
        return "Error"

    return f'{number}{suit}'


def get_score(card: str):
    """Gets the score of the card (e.g. 8H returns 8). Return 0 if the card is invalid"""
    score = 0
    number: int = 0
    for i, char in enumerate(card):
        if char in string.ascii_letters:
            card = card.replace(char, "").strip()
        elif number in range(13):
            score += number
        number = int(card[:i])
    return score
