class Color:

    def __init__(self, color, value, card_count):
        self.color = color
        self.value = value
        self.card_count = card_count

    def __repr__(self):
        return f'Color({self.color})'


RED = Color('Red', 2, 2)
YELLOW = Color('Yellow', 2, 2)
PURPLE = Color('Purple', 2, 2)
ORANGE = Color('ORANGE', 3, 3)
BLUE = Color('Blue', 3, 3)
GREEN = Color('Green', 4, 4)
PINK = Color('Pink', 5, 5)