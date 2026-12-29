from player import PLAYER_ONE, PLAYER_TWO, PLAYERS
from deck import deck
from geisha import GEISHAS
from functions import display_board, screen_clear, display_hand, secret

def display_used_actions():
    print(f"{current_player}'s used actions: {current_player.used_action}")
    print(f"{other_player}'s used actions: {other_player.used_action}")



print('Welcome to Hanamikoji!\n')

print('Action Command list\n')
print('1: Secret - Hide one card. Reveal and place it on your side at the end of the round.')
print('2: Trade-off - Discard two cards. They are removed from play for this round.')
print('3: Gift - Offer three cards. Your opponent chooses one; you keep the other two. All three are placed on the appropriate Geisha fields.')
print('4: Competition - Offer two pairs of cards. Your opponent chooses one pair; you receive the other. All four cards are placed on the appropriate Geisha fields.\n')

confirmed_player_one = input('Player one, press ENTER once you have understood the rules.')
confirmed_player_two = input('Player two, press ENTER once you have understood the rules.')

screen_clear()

current_player = PLAYER_ONE
other_player = PLAYER_TWO

deck.deal_to_players(PLAYERS)

game_running = True
turn = 1
action_completed = False
winner_decided = False


while turn < 9 and game_running is True and winner_decided is False:

    action_completed = False
    deck.draw_card(current_player)

    while not action_completed:

        display_board()
        display_used_actions()
        
        command = input(f'{current_player}, choose an action (Turn {turn}) >')

        screen_clear()

        if command in current_player.used_action:
            print('Action has been used!')
            correct_action = False

        elif command == '1':
            action_completed = secret(current_player)


        elif command == '2':
            print('Trade-off')
            display_board()
            print(f"Current player's hand: {current_player.hand}")

            cards_selected = 0 

            while cards_selected < 2:

                try:
                    print(f'Cards selected: {cards_selected}')
                    tradeoff_card = int(input(f'{current_player}, choose a card you want to discard by choosing a number between 1 and {len(current_player.hand)} >'))
                    
                    
                    if 1 <= tradeoff_card <= len(current_player.hand):
                        current_player.tradeoff.append(current_player.hand.pop(tradeoff_card - 1))
                        
                        cards_selected += 1

                        print(f'Cards selected: {cards_selected}')
                        print(f"Current player's hand: {current_player.hand}")
                    
                    else:
                        print(f'Input must be between 1 and {len(current_player.hand)}')
                
                except ValueError:
                    print('Input must be a positive integer!')

            print(f'Cards selected: {cards_selected}')
                         
            action_completed = True
                    
            print(f"({current_player}'s tradeoff cards: {current_player.tradeoff})")
            print(current_player.hand)
            current_player.used_action.append('2')

        elif command == '3':
            print('Gift')
            display_board()
            print(f"Current player's hand: {current_player.hand}")

            gift_cards_selected = 0
            gift_list = []
      
            while gift_cards_selected < 3:

                try:
                    gift_card = int(input(f'{current_player}, choose a card by choosing a number between 1 and {len(current_player.hand)} >'))
                    
                    if 1 <= gift_card <= len(current_player.hand):

                        gift_list.append(current_player.hand.pop(gift_card-1))
                        gift_cards_selected += 1
                        print(f"Current player's hand: {current_player.hand}")
                    
                    else:
                        print(f'Input must be between 1 and {len(current_player.hand)}')
                
                except ValueError:
                    print('Input must be a positive integer!')    

            clear_screen()
            display_board()

            print(gift_list)
            gift_cards_selected = 0

            while gift_cards_selected < 1:
                try:
                    gift_card = int(input(f'{other_player}, choose a card by choosing a number between 1 and {len(gift_list)} >'))
                    
                    if 1 <= gift_card <= len(gift_list):
                        GEISHAS[gift_list[gift_card-1].color].fields[other_player].append(gift_list.pop(gift_card - 1))
                        gift_cards_selected += 1
                    
                    else:
                        print(f'Input must be between 1 and {len(gift_list)}')
                
                except ValueError:
                    print('Input must be a positive integer!')

            for card in gift_list:
                GEISHAS[card.color].fields[current_player].append(card)

            action_completed = True
            print(current_player.hand)
            current_player.used_action.append('3')

        elif command == '4': #competition
            print('Competition!')
            clear_screen()
            print(f"Current player's hand: {current_player.hand}")
            
            cards_selected = 0
            competition_list_one = []
      
            while cards_selected < 2:
                try:
                    #clear_screen()
                    display_board()
                    print(f"Current player's hand: {current_player.hand}")
                    competition_card = int(input(f'{current_player}, choose a card for the first set of two cards by choosing a number between 1 and {len(current_player.hand)} >'))
                    
                    if 1 <= competition_card <= len(current_player.hand):

                        competition_list_one.append(current_player.hand.pop(competition_card-1))
                        cards_selected += 1
                        clear_screen()
                        print(f"Current player's hand: {current_player.hand}")
                        print(f'Set one: {competition_list_one}')
                        
                    
                    else:
                        print(f'Input must be between 1 and {len(current_player.hand)}')
                
                except ValueError:
                    print('Input must be a positive integer!')    

            clear_screen()
            display_board()

            print(f'Set one: {competition_list_one}')
            cards_selected = 0
            competition_list_two = []

            while cards_selected < 2:
                try:
                   
                    competition_card = (input(f'{current_player}, choose a card for the second set of two cards by choosing a number between 1 and {len(current_player.hand)} >'))
                    
                    if 1 <= int(competition_card) <= len(current_player.hand):

                        competition_list_two.append(current_player.hand.pop(int(competition_card)-1))
                        cards_selected += 1
                        print(f"Current player's hand: {current_player.hand}")
                        
                    else:
                        print(f'Input must be between 1 and {len(current_player.hand)}')
                
                except ValueError:
                    print('Input must be a positive integer!')          

            clear_screen()
            display_board()
            competition_list_selected = 0

            while competition_list_selected < 1:
                print(f'Set one: {competition_list_one}')
                print(f'Set two: {competition_list_two}')

                try:
                    
                    choice = (input(f'{other_player}, choose the set of cards you want by choosing a number between 1 and 2 >'))
                    
                    if int(choice) == 1:
                        for card in competition_list_one:
                            GEISHAS[card.color].fields[other_player].append(card)
                            
                        for card in competition_list_two:
                            GEISHAS[card.color].fields[current_player].append(card)    
                        competition_list_selected += 1

                    elif int(choice) == 2:
                        for card in competition_list_one:
                            GEISHAS[card.color].fields[current_player].append(card)
                            
                        for card in competition_list_two:
                            GEISHAS[card.color].fields[other_player].append(card)    
                        competition_list_selected += 1 
                    
                    else:
                        print(f'Input must be either 1 or 2!')
                
                except ValueError:
                    print('Input must be a positive integer!')

            action_completed = True

            print(current_player.hand)
            current_player.used_action.append('4')

        elif command.lower() == 'field':
            for color in GEISHAS:
                for player in GEISHAS[color].fields:
                    print(f'{color} : {player} : {GEISHAS[color].fields[player]}')
        
        elif command.lower() == 'quit':
            print('Player has quit the game.')
            game_running = False
            break

    current_player, other_player = other_player, current_player
    turn += 1
    
    if not game_running:
        break

    if len(current_player.used_action) + len(other_player.used_action) == 8:
        print('All actions used up! Time for end-phase!')

        GEISHAS[current_player.secret[0].color].fields[current_player].append(current_player.secret.pop())
        GEISHAS[other_player.secret[0].color].fields[other_player].append(other_player.secret.pop())


        #key display logic
        for geisha in GEISHAS.values():
            print(f'Player One: {len(geisha.fields[PLAYER_ONE])} | {geisha!r} | Player Two: {(len(geisha.fields[PLAYER_TWO]))}')

        for geisha in GEISHAS.values():
            player_one_count = len(geisha.fields[PLAYER_ONE])
            player_two_count = len(geisha.fields[PLAYER_TWO])

            if player_one_count > player_two_count:
                geisha.marker = PLAYER_ONE

            elif player_one_count < player_two_count:
                geisha.marker = PLAYER_TWO

        for geisha in GEISHAS.values():
            print(f'{geisha!r} owned by: {geisha.marker}')

    


    
