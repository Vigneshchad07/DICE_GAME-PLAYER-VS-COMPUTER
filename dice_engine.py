import random

def roll_dice(count=1):
    """Returns a list of random numbers between 1 and 6 based on count."""
    return [random.randint(1, 6) for _ in range(count)]

def determine_winner(player_score, computer_score):
    """Determines the winner based on scores."""
    if player_score > computer_score:
        return "Player"
    elif computer_score > player_score:
        return "Computer"
    else:
        return "Tie"
