import random

wins = losses = ties = 0
moves = ['r', 'p', 's']

for _ in range(0,10):
    player_move = random.choice(moves)
    computer_move = random.choice(moves)

    if player_move == computer_move:
        ties += 1
    elif (
        (player_move == 'r' and computer_move == 's') or
        (player_move == 'p' and computer_move == 'r') or
        (player_move == 's' and computer_move == 'p')
    ):
        wins += 1
    else:
        losses += 1

print(wins, losses, ties)
