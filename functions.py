from geisha import GEISHAS
from player import PLAYER_ONE, PLAYER_TWO

def display_board():
    print('Board\n')
    
    for geisha in GEISHAS.values():
        print(f'Player One: {len(geisha.fields[PLAYER_ONE])} | {geisha!r} (Value: {geisha.color.value}) | Player Two: {(len(geisha.fields[PLAYER_TWO]))}')

def screen_clear():
    print("\033[2J\033[H", end="")
    print('\n')

def display_hand(current_player):
    print(f"Current player's hand: {current_player.hand}")


def secret(current_player):
    print('Secret')
    display_board()
    display_hand(current_player)
    
    try:
        secret_card = int(input(f'{current_player}, choose a card you want to set aside by choosing a number between 1 and {len(current_player.hand)} >'))
        if 1 <= secret_card <= len(current_player.hand):
            current_player.secret.append(current_player.hand.pop(secret_card-1))
            print(f"({current_player}'s secret card: {current_player.secret})")
            print(current_player.hand)

            current_player.used_action.append('1')
            return True

        else:
            print(f'Input must be between 1 and {len(current_player.hand)}! Try again!')
            return False

    except ValueError:
        print('Input must be a positive integer! Try again!')
        return False