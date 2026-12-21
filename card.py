import random

class Card:

    def __init__(self, color):
        self.color = color

    def __repr__(self):
        return f'Card({self.color.color})'