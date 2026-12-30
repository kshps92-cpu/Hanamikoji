from geisha import GEISHAS
from player import PLAYER_ONE, PLAYER_TWO
from deck import deck

def pre_round_setup(current_player):
    display_board()
    display_hand(current_player)
    display_secret_card(current_player)
    display_tradeoff_cards(current_player)
    
def display_board():
    print('\n')
    for geisha in GEISHAS.values():
        print(f'Player One: {len(geisha.fields[PLAYER_ONE])} | {geisha!r} (Value: {geisha.color.value}) | Player Two: {(len(geisha.fields[PLAYER_TWO]))}')

def screen_clear():
    print("\033[2J\033[H", end="")
    print('\n')

def display_hand(current_player):
    print(f"{current_player}'s hand: {current_player.hand}")

def secret(current_player):
    print('Secret')
    display_board()
    display_hand(current_player)
    
    try:
        secret_card = int(input(f'{current_player}, choose a card you want to set aside by choosing a number between 1 and {len(current_player.hand)} >'))
        if 1 <= secret_card <= len(current_player.hand):
            current_player.secret.append(current_player.hand.pop(secret_card-1))
            display_secret_card(current_player)
            display_hand(current_player)
            current_player.used_action.append('1')
            return True

        else:
            print(f'Input must be between 1 and {len(current_player.hand)}! Try again!')
            return False

    except ValueError:
        print('Input must be a positive integer! Try again!')
        return False

def display_secret_card(current_player):
    print(f"{current_player}'s secret card: {current_player.secret}")

def trade_off(current_player):
    print('Trade-off')
    display_board()
    display_hand(current_player)
    cards_selected = 0 

    while cards_selected < 2:
        try:
            print(f'Cards selected: {cards_selected}')
            tradeoff_card = int(input(f'{current_player}, choose a card you want to discard by choosing a number between 1 and {len(current_player.hand)} >'))
                    
            if 1 <= tradeoff_card <= len(current_player.hand):
                current_player.tradeoff.append(current_player.hand.pop(tradeoff_card - 1))     
                cards_selected += 1
                print(f'Cards selected: {cards_selected}')
                display_hand(current_player)

                if cards_selected == 2:
                    current_player.used_action.append('2')
                    display_tradeoff_cards(current_player)
                    display_hand(current_player)
                    return True  
            else:
                print(f'Input must be between 1 and {len(current_player.hand)}')
                return False
                
        except ValueError:
            print('Input must be a positive integer!')
            return False
        
    print(f'Cards selected: {cards_selected}')

def display_tradeoff_cards(current_player):
    print(f"{current_player}'s trade-off cards: {current_player.tradeoff}")

def gift(current_player, other_player):
    print('Gift')
    display_board()
    display_hand(current_player)
    gift_cards_selected = 0
    gift_list = []
      
    while gift_cards_selected < 3:
        try:
            gift_card = int(input(f'{current_player}, choose a card by choosing a number between 1 and {len(current_player.hand)} >'))
                    
            if 1 <= gift_card <= len(current_player.hand):
                gift_list.append(current_player.hand.pop(gift_card-1))
                gift_cards_selected += 1
                display_hand(current_player)
                    
            else:
                print(f'Input must be between 1 and {len(current_player.hand)}')
                
        except ValueError:
            print('Input must be a positive integer!')    

    screen_clear()
    display_board()
    gift_cards_selected = 0

    while gift_cards_selected < 1:
        try:
            display_hand(other_player)
            print(f'Gift set: {gift_list}')
            gift_card = int(input(f'{other_player}, choose a card by choosing a number between 1 and {len(gift_list)} >'))
                    
            if 1 <= gift_card <= len(gift_list):
                GEISHAS[gift_list[gift_card-1].color].fields[other_player].append(gift_list.pop(gift_card - 1))
                gift_cards_selected += 1

                if gift_cards_selected == 1:
                    display_hand(current_player)
                    current_player.used_action.append('3')
                    for card in gift_list:
                        GEISHAS[card.color].fields[current_player].append(card)
                    return True
                    
            else:
                print(f'Input must be between 1 and {len(gift_list)}')
                return False
                
        except ValueError:
            print('Input must be a positive integer!')
            return False



 