# pylint: skip-file

"""File for tests written by you - the trainee"""

from blackjack import generate_deck, points_for, play, get_next_card_from_deck, deal_card_to_player, dealers_turn, compare_hands, place_bet, pay_user
from support.testing_util import player_chooses


def test_points_for_9H_AD():
    """points_for() calculates the correct amount of points when only number cards are used"""

    assert points_for(['9H', 'AD']) == 20


def test_get_next_card_from_deck():
    deck = ["2H", "5D", "3C", "6C", "2D", "7H", "3S"]
    assert get_next_card_from_deck(deck) == "2H"


def test_deal_card_to_player():
    deck = ["2H", "5D", "3C", "6C", "2D", "7H", "3S"]
    player = {
        "hand": [],
        "name": "Tyler"
    }
    deal_card_to_player(deck, player)
    assert player["hand"] == ["2H"]


def test_deal_card_to_dealer():
    deck = ["5D", "3C", "6C", "2D", "7H", "3S", "2H"]
    player = {
        "hand": [],
        "name": "Dealer"
    }
    deal_card_to_player(deck, player)
    assert player["hand"] == ["5D"]


def test_dealers_turn_hit():
    deck = ["5D", "3C", "6C", "2D", "7H", "3S", "2H"]
    dealer = {
        "hand": [],
        "score": 0
    }
    assert dealers_turn(deck, dealer) == False


def test_dealers_turn_stick():
    deck = ["5D", "3C", "6C", "2D", "7H", "3S", "2H"]
    dealer = {
        "hand": ["8D", "10D"],
        "score": 0
    }
    assert dealers_turn(deck, dealer) == True


def test_dealers_turn_bust():
    deck = ["5D", "3C", "6C", "2D", "7H", "3S", "2H"]
    dealer = {
        "hand": ["5D", "10H", "10D"],
        "score": 0
    }
    assert dealers_turn(deck, dealer) == True


def test_compare_hands_win():
    player = {
        "hand": ["AS", "10H"]
    }

    dealer = {
        "hand": ["2H", "4D"]
    }

    assert compare_hands(player, dealer) == "You win!"


def test_compare_hands_lose():
    player = {
        "hand": ["2H", "4D"]
    }

    dealer = {
        "hand": ["AS", "10H"]
    }

    assert compare_hands(player, dealer) == "You lose!"


def test_compare_hands_draw():
    player = {
        "hand": ["2H", "4D"]
    }

    dealer = {
        "hand": ["2S", "4H"]
    }

    assert compare_hands(player, dealer) == "Draw!"


def test_compare_hands_draw_play(capsys, monkeypatch):
    seed = 1295230153312
    inputs = iter(['Tyler', 'stick'])
    monkeypatch.setattr('builtins.input', lambda _: next(inputs))

    play(seed)

    output = capsys.readouterr().out
    printed_lines = output.split("\n")

    assert printed_lines[-2] == "Draw!"


def test_player_order(capsys, monkeypatch):
    seed = 123456
    inputs = iter(['Tyler', 'stick'])
    monkeypatch.setattr('builtins.input', lambda _: next(inputs))

    play(seed)

    output = capsys.readouterr().out
    printed_lines = output.split("\n")

    player_line_index = 0
    dealer_line_index = 0

    for i, line in enumerate(printed_lines):
        if "Your hand" in line:
            player_line_index = i
        if "Dealer's hand" in line:
            dealer_line_index = i

    player_before_dealer = True if player_line_index < dealer_line_index else False

    assert player_before_dealer == True


def test_place_bet_small():
    player = {
        "name": "Tyler",
        "hand": [],
        "money": 10
    }

    assert place_bet(player, 2) == True and player["money"] == 8


def test_place_bet_all():
    player = {
        "name": "Tyler",
        "hand": [],
        "money": 10
    }

    assert place_bet(player, 10) == True and player["money"] == 0


def test_place_bet_more():
    player = {
        "name": "Tyler",
        "hand": [],
        "money": 10
    }

    assert place_bet(player, 12) == False and player["money"] == 10


def test_pay_user_positive():
    player = {
        "name": "Tyler",
        "hand": [],
        "money": 10
    }

    assert pay_user(player, 5) == True and player["money"] == 15


def test_pay_user_negative():
    player = {
        "name": "Tyler",
        "hand": [],
        "money": 10
    }

    assert pay_user(player, -5) == False and player["money"] == 10
