from color import RED, ORANGE, PURPLE, YELLOW, BLUE, GREEN, PINK
from player import PLAYERS
from card import Card
import random



class Deck:

    def __init__(self):
        self.cards = []

    def __repr__(self):
        return f'Deck({self.cards})'

    def put_card_in_deck(self, color):
        for i in range(color.card_count):
            self.cards.append(Card(color))

    def deal_to_players(self,players):
        random.shuffle(self.cards)
        self.cards.pop(0)
        for x in range(2):
            for i in range(6):
                players[x].hand.append(self.cards.pop())

    def draw_card(self, player):
        player.hand.append(self.cards.pop())

deck = Deck()

deck.put_card_in_deck(RED)
deck.put_card_in_deck(ORANGE)
deck.put_card_in_deck(PURPLE)
deck.put_card_in_deck(YELLOW)
deck.put_card_in_deck(BLUE)
deck.put_card_in_deck(GREEN)
deck.put_card_in_deck(PINK)

