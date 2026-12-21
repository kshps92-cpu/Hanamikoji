from color import RED, YELLOW, PURPLE, ORANGE, BLUE, GREEN, PINK

class Geisha:

    def __init__(self, color):
        self.color = color
        self.player_one_field = []
        self.player_two_field = []

    def __repr__(self):
        return f'Geisha(self.color.color)'


RED_GEISHA = Geisha(RED)
YELLOW_GEISHA = Geisha(YELLOW)
PURPLE_GEISHA = Geisha(PURPLE)
ORANGE_GEISHA = Geisha(ORANGE)
BLUE_GEISHA = Geisha(BLUE)
GREEN_GEISHA = Geisha(GREEN)
PINK_GEISHA = Geisha(PINK)





print(RED_GEISHA.color)