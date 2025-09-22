"""An OOP game ob Blackjack."""


class Card:
    """A card class that stores a Rank and a Suit."""

    def __init__(self, rank: str, suit: str) -> None:
        """Initialises a Card object with a Rank and a Suit."""
        self.rank = rank
        self.suit = suit.upper()

    def to_string(self) -> str:
        """Returns the correct string to represent the card"""
        return f'{self.rank}{self.suit}'

    def get_points(self) -> int:
        """Gets the correct number of points for a card"""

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

        score = int(str(card_values.get(self.rank)))
        return score


class Hand:
    """A hand class that stores a list of cards."""

    def __init__(self, cards: list) -> None:
        """Initialises a Hand object that contains a list of Cards."""
        all_cards = all(isinstance(card, Card) for card in cards)

        if not all_cards:
            raise TypeError('A Hand can only contain Cards')

        self.cards = cards

    def get_points(self) -> int:
        """Calculates the total points for a hand of cards"""
        score = 0

        if len(self.cards) <= 0:
            return 0

        if self.cards[0].rank == 'A' and self.cards[1].rank == 'A':
            return 21

        for card in self.cards:
            score += card.get_points()

        return score


class Deck:
    """A deck class that stores a deck of cards."""

    def __init__(self) -> None:
        """Generates a deck of cards."""
        self.cards: list[Card] = []

        suits = ["S", "D", "C", "H"]
        numbers = ["A", "2", "3", "4", "5", "6",
                   "7", "8", "9", "10", "J", "Q", "K"]

        for suit in suits:
            for rank in numbers:
                self.cards.append(Card(rank, suit))

    def draw(self) -> Card:
        """Removes and returns the top card from the deck"""
        return self.cards.pop(0)

    def get_cards(self) -> list[Card]:
        """Returns a list of Cards in the deck."""
        return self.cards

    def shuffle(self) -> None:
        """Shuffles the cards in this deck"""
        print(self.cards)
