import os

SCORE_FILE = "dice_scores.txt"

def save_score(winner):
    """Appends the winner of a round to the score file."""
    with open(SCORE_FILE, "a") as file:
        file.write(f"{winner}\n")

def get_total_scores():
    """Reads the score file and returns a summary of wins."""
    if not os.path.exists(SCORE_FILE):
        return {"Player": 0, "Computer": 0, "Tie": 0}
    
    scores = {"Player": 0, "Computer": 0, "Tie": 0}
    with open(SCORE_FILE, "r") as file:
        for line in file:
            winner = line.strip()
            if winner in scores:
                scores[winner] += 1
    return scores

def clear_scores():
    """Deletes the score history file."""
    if os.path.exists(SCORE_FILE):
        os.remove(SCORE_FILE)
