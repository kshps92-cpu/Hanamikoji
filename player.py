class Player:

    def __init__(self, number):
        self.number = number
        self.hand = []
        self.secret = []
        self.tradeoff = []
        self.used_action = []

    def __repr__(self):
        return f'Player {self.number}'


PLAYER_ONE = Player('ONE')
PLAYER_TWO = Player('TWO')

PLAYERS = [PLAYER_ONE, PLAYER_TWO]