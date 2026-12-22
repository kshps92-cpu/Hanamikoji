from player import PLAYER_ONE, PLAYER_TWO, PLAYERS
from deck import deck

print('Welcome to Hanamikoji!')

deck.deal_to_players(PLAYERS)

game_running = True

turn = 1
action_completed = False

current_player = PLAYER_ONE

while turn < 9 and game_running is True:

    print(f'Turn {turn}')
    action_completed = False
    deck.draw_card(current_player)

    while not action_completed:

        print(f'ACTION: {action_completed}')
        

        print(f"{current_player}'s turn")
        print(f"Current player's hand: {current_player.hand}")
        command = input(f'{current_player}, choose action >')

        if command in current_player.used_action:
            print('Action has been used!')
            correct_action = False

        elif command == '1':
            print('Secret')
            print(f"Current player's hand: {current_player.hand}")
    
            try:
                secret_card = int(input(f'{current_player}, choose a card you want to set aside by choosing a number between 1 and {len(current_player.hand)} >'))
                if 1 <= secret_card <= len(current_player.hand):
                    current_player.secret.append(current_player.hand.pop(secret_card-1))
                    print(f"({current_player}'s secret card: {current_player.secret})")
                    print(current_player.hand)

                    action_completed = True
                    current_player.used_action.append('1')
                    turn += 1

                    if current_player == PLAYER_ONE:
                        current_player = PLAYER_TWO
                    else:
                        current_player = PLAYER_ONE

                else:
                    print(f'Input must be between 1 and {len(current_player.hand)}')

            
            except ValueError:
                print('Input must be a positive integer!')

        elif command == '2':
            print('Trade-off')
            print(f"Current player's hand: {current_player.hand}")

            cards_selected = 0 

            while cards_selected < 2:

                try:
                    print(f'Cards selected: {cards_selected}')
                    tradeoff_card = int(input(f'{current_player}, choose a card you want discard by choosing a number between 1 and {len(current_player.hand)} >'))
                    
                    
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
                         
            turn += 1
            action_completed = True
                    
            print(f"({current_player}'s tradeoff cards: {current_player.tradeoff})")
            print(current_player.hand)
            current_player.used_action.append('2')

            if current_player == PLAYER_ONE:
                current_player = PLAYER_TWO
                                
            else:
                current_player = PLAYER_ONE

        elif command == '3':
            print('Gift')
            print(f"Current player's hand: {current_player.hand}")

        elif command == '4': #competition
            print('Competition!')
            print(f"Current player's hand: {current_player.hand}")

        elif command.lower() == 'quit':
            print('Player has quit the game.')
            game_running = False
            break

    if game_running == False:
        break