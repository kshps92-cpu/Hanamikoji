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

turn = 1
game_running = True

current_player = PLAYER_ONE

while turn < 9 and game_running == True:

    print(f'Turn {turn}')

    deck.draw_card(current_player)
    action_completed = False
    
    while not action_completed:    
        print(f"{current_player}'s turn")
        print(f"Current player's hand: {current_player.hand}")
        command = input(f'{current_player}, choose action >')

        if command in current_player.used_action:
            print('Action has been used!')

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
                    current_player.used_action = '1'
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
            
            try:
                tradeoff_card = int(input(f'{current_player}, choose a card you want discard by choosing a number between 1 and {len(current_player.hand)} >'))
                if 1 <= tradeoff_card <= len(current_player.hand):
                    current_player.tradeoff.append(current_player.hand.pop(tradeoff_card - 1))
                    tradeoff_card = int(input(f'{current_player}, choose another card you want discard by choosing a number between 1 and {len(current_player.hand)} >'))
                    print(f"Current player's hand: {current_player.hand}")

                    if 1 <= tradeoff_card <= len(current_player.hand):
                        current_player.tradeoff.append(current_player.hand.pop(tradeoff_card - 1))

                        action_completed = True
                        current_player.used_action = '2'
                        turn += 1
                        
                        print(f"({current_player}'s tradeoff cards: {current_player.tradeoff})")
                        print(current_player.hand)

                        if current_player == PLAYER_ONE:
                            current_player = PLAYER_TWO
                        else:
                            current_player = PLAYER_ONE

                    else:
                        print(f'Input must be between 1 and {len(current_player.hand)}')
                    
                else:
                    print(f'Input must be between 1 and {len(current_player.hand)}')
                
            except ValueError:
                print('Input must be a positive integer!')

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