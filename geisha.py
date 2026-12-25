from color import RED, YELLOW, PURPLE, ORANGE, BLUE, GREEN, PINK
from player import PLAYER_ONE, PLAYER_TWO

class Geisha:

    def __init__(self, color):
        self.color = color
        self.fields = { PLAYER_ONE: [], PLAYER_TWO: [] }
        self.marker = None

    def __repr__(self):
        return f'Geisha(self.color.color)'


RED_GEISHA = Geisha(RED)
YELLOW_GEISHA = Geisha(YELLOW)
PURPLE_GEISHA = Geisha(PURPLE)
ORANGE_GEISHA = Geisha(ORANGE)
BLUE_GEISHA = Geisha(BLUE)
GREEN_GEISHA = Geisha(GREEN)
PINK_GEISHA = Geisha(PINK)

GEISHAS = {
    RED: Geisha(RED), 
    BLUE: Geisha(BLUE),
    GREEN: Geisha(GREEN),
    YELLOW: Geisha(YELLOW),
    ORANGE: Geisha(ORANGE),
    PURPLE: Geisha(PURPLE),
    PINK: Geisha(PINK)
}