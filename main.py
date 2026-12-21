from player import PLAYER_ONE, PLAYER_TWO, PLAYERS
from deck import deck

print('Welcome to Hanamikoji!')

deck.deal_to_players(PLAYERS)

player_one_secret = [] #one card face down

player_one_trade_off = [] #two cards discarded

player_one_gift_to_player_two = [] #two cards to opponent
player_one_gift_to_self = [] #one card to self

player_one_competetion_set_one = [] #set one, two cards
player_one_competetion_set_two = [] #set two, two cards

current_player = PLAYER_ONE
turn = 0

while turn < 8:
    deck.draw_card(current_player)
    action_completed = False
    
    while not action_completed:    
        print(f"{current_player}'s turn")
        command = input(f'{current_player}, choose action ')

        if command == '1': #secret
            print(f"Current player's hand: {current_player.hand}")
        
            try:
                secret_card = int(input(f'{current_player}, choose a card you want to set aside by choosing a number between 1 and {len(current_player.hand)}'))
                if 1 <= secret_card <= len(current_player.hand):
                    current_player.facedown.append(current_player.hand.pop(secret_card-1))
                    print(f"({current_player}'s face-down card: {current_player.facedown})")
                    print(current_player.hand)

                    action_completed = True

                    if current_player == PLAYER_ONE:
                        current_player = PLAYER_TWO
                    else:
                        current_player = PLAYER_ONE

                else:
                    print(f'Input must be between 1 and {len(current_player.hand)}')

            
            except ValueError:
                print('Input must be a positive integer!')



        

        elif command == '2': #trade-off
            print('Action two!')

        elif command == '3': #gift
            print('Action three!')

        elif command == '4': #competition
            print('Action four!')

        elif command.lower() == 'quit':
            print('Player has quit the game.')
            break