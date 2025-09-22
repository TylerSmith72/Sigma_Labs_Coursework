"""
A text-based game of blackjack between the player and the computer.
"""

from time import time
from random import Random
import argparse

LOSE_MESSAGE = "You lose!"
WIN_MESSAGE = "You win!"
DRAW_MESSAGE = "Draw!"


def shuffle(deck: list, seed: int) -> list[str]:
    """Randomises a deck of cards"""
    copy_of_deck = deck.copy()
    Random(seed).shuffle(copy_of_deck)
    return copy_of_deck


def generate_deck() -> list[str]:
    """Generates a deck of cards and returns them"""
    cards = []
    suits = ["S", "D", "C", "H"]
    numbers = ["A", "2", "3", "4", "5", "6",
               "7", "8", "9", "10", "J", "Q", "K"]

    for suit in suits:
        for number in numbers:
            cards.append(f'{number}{suit}')
    return cards


def points_for(cards: list[str]) -> int:
    """Calculates the amount of points for a given list of cards"""
    score: int = 0

    card_values = {
        "A": "11",
        "2": "2",
        "3": "3",
        "4": "4",
        "5": "5",
        "6": "6",
        "7": "7",
        "8": "8",
        "9": "9",
        "10": "10",
        "J": "10",
        "Q": "10",
        "K": "10"
    }

    found_values = []

    for card in cards:
        # print("Value: " + str(card_values.get(card[:-1])))
        found_values.append(card[:-1])

        if len(found_values) > 1 and found_values[0] == "A" and found_values[1] == "A":
            return 21

        score += int(str(card_values.get(card[:-1])))
    return score


def get_next_card_from_deck(deck: list[str]) -> str:
    """Gets the next card from the deck and returns it"""

    return deck.pop(0)


def deal_card_to_player(deck: list[str], player: dict) -> None:
    """
    Draws a card from the deck and adds it to the player's hand
    """

    card = get_next_card_from_deck(deck)
    player["hand"].append(card)


def player_turn(deck: list[str], player: dict) -> bool:
    """
    Asks the player for their next choice and changes the game state
    based on their response of either 'hit' or 'stick'
    """

    print(
        f"Your hand is {', '.join(player['hand'])}({points_for(player['hand'])} points)")

    if points_for(player["hand"]) > 21:
        return False

    # Accept the choice from the player
    action = input('What do you want to do? ("hit" or "stick")')

    if action == "hit":
        print("Hitting")
        deal_card_to_player(deck, player)

        return True
    return False  # End the player's turn


def dealers_turn(deck: list, player: dict) -> bool:
    """
    Makes the dealer 'hit' or 'stick' based on their current score. True = Now players turn
    """
    if points_for(player["hand"]) != 0:
        print(
            f"Dealer's hand is {', '.join(player['hand'])}({points_for(player['hand'])} points)")

    if points_for(player["hand"]) <= 16:
        deal_card_to_player(deck, player)

        return False
    return True


def place_bet(player: dict, amount: int) -> bool:
    """Removes money from the player's balance. Returns True is successful."""
    if player["money"] - amount < 0:
        return False

    player["money"] -= amount
    return True


def pay_user(player: dict, amount: int) -> bool:
    """Adds money to the player's balance. Returns True is successful."""
    if amount <= 0:
        return False

    player["money"] += amount
    return True


def compare_hands(player: dict, dealer: dict) -> str:
    """Compares the scores of the hands of two players."""
    if points_for(player["hand"]) > 21:     # Player bust
        return LOSE_MESSAGE

    if points_for(dealer["hand"]) > 21:   # Dealer bust
        return WIN_MESSAGE

    if points_for(player["hand"]) < points_for(dealer["hand"]):
        return LOSE_MESSAGE

    if points_for(player["hand"]) > points_for(dealer["hand"]):
        return WIN_MESSAGE

    return DRAW_MESSAGE


def play(seed: int) -> None:
    """
    Generates a deck and deals cards to the player and dealer.

    The 'seed' parameter is used to set a specific game. If you play the game
    with seed=313131 it will always have the same outcome (the order the cards are dealt)
    """
    new_deck = generate_deck()
    shuffled_deck = shuffle(new_deck, seed)
    name = input("What is your name?")

    print(f"Player {name} has entered the game")

    player = {
        "hand": [shuffled_deck.pop(0), shuffled_deck.pop(0)],
        "name": name,
        "money": 10
    }

    dealer = {
        "hand": []
    }

    is_player_turn = True

    while is_player_turn:
        is_player_turn = player_turn(shuffled_deck, player)

    if points_for(player["hand"]) <= 21:
        while not is_player_turn:
            is_player_turn = dealers_turn(shuffled_deck, dealer)

    print(compare_hands(player, dealer))


def get_seed() -> int:
    """
    You can safely ignore this function. It is used to accept a seed from the command line.
    For example

    python3 blackjack.py --seed 313131

    Would play the game with defined seed of 313131
    """
    parser = argparse.ArgumentParser("blackjack")
    parser.add_argument(
        "--seed", dest='seed', help="The seed that a game will be played with", type=float)
    args = parser.parse_args()
    seed = args.seed

    # If no seed is given, use the current time as the seed
    if seed is None:
        return time()

    return seed


if __name__ == "__main__":
    game_seed = get_seed()
    play(game_seed)
