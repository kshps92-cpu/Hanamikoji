class Player:

    def __init__(self, number):
        self.number = number
        self.hand = []

PLAYER_ONE = Player(1)
PLAYER_TWO = Player(2)

class Card:

    def __init__(self, color):
        self.color = color

RED_CARD = Card(RED)
RED_CARD = Card(RED)
RED_CARD = Card(RED)
RED_CARD = Card(RED)
RED_CARD = Card(RED)
RED_CARD = Card(RED)
RED_CARD = Card(RED)


class Deck:

    def __init__(self):
        self.cards = []

    def put_card_in_deck(self, card):
        self.cards.append(card)

deck = Deck()

class Color:

    def __init__(self, color, value, card_count):
        self.color = color
        self.value = value
        self.card_count = card_count

RED = Color('Red', 2, 2)
ORANGE = Color('Orange', 2, 2)
PURPLE = Color('Purple', 2, 2)
YELLOW = Color('Yellow', 2, 2)
BLUE = Color('Blue', 3, 3)
GREEN = Color('Green', 4, 4)
PINK = Color('Pink', 5, 5)


class Geisha:

    def __init__(self, color):
        self.color = color


RED_GEISHA = Geisha(RED)
ORANGE_GEISHA = Geisha(ORANGE)
PURPLE_GEISHA = Geisha(PURPLE)
YELLOW_GEISHA = Geisha(YELLOW)
BLUE_GEISHA = Geisha(BLUE)
GREEN_GEISHA = Geisha(GREEN)
PINK_GEISHA = Geisha(PINK)
        