class Player:

    def __init__(self, number):
        self.number = number
        self.hand = []

    def __repr__(self):
        return f'Player({self.number})'


PLAYER_ONE = Player(1)
PLAYER_TWO = Player(2)

PLAYERS = [PLAYER_ONE, PLAYER_TWO]