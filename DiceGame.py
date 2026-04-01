import dice_engine
import score_manager
import time

def main():
    print("Welcome to the Dice Game: Player vs Computer!")
    print("---------------------------------------------")
    player_name = input("Enter your name: ").strip() or "Player"
    
    while True:
        print("\nOptions:")
        print("1. Play a Round")
        print("2. View Score History")
        print("3. Clear History")
        print("4. Exit")
        
        choice = input("Enter your choice (1-4): ")
        
        if choice == '1':
            try:
                num_dice = int(input(f"\n{player_name}, how many dice would you like to roll? "))
                if num_dice <= 0:
                    print("Please enter a positive number of dice.")
                    continue
            except ValueError:
                print("Invalid input. Please enter a valid number.")
                continue

            input(f"Press Enter to roll your {num_dice} dice...")
            print("\nRolling...")
            time.sleep(0.5)
            
            player_rolls = dice_engine.roll_dice(num_dice)
            player_score = sum(player_rolls)
            print(f"{player_name} rolled: {player_rolls} (Total: {player_score})")
            
            print("\nComputer is rolling...")
            time.sleep(1)
            
            computer_rolls = dice_engine.roll_dice(num_dice)
            computer_score = sum(computer_rolls)
            print(f"Computer rolled: {computer_rolls} (Total: {computer_score})")
            
            winner = dice_engine.determine_winner(player_score, computer_score)
            
            if winner == "Tie":
                print("It's a tie!")
            elif winner == "Player":
                print(f"Congratulations {player_name}, you win!")
            else:
                print(f"The winner is: {winner}!")
            
            score_manager.save_score(winner)
            
        elif choice == '2':
            scores = score_manager.get_total_scores()
            print("\n--- Score History ---")
            print(f"{player_name} Wins: {scores['Player']}")
            print(f"Computer Wins: {scores['Computer']}")
            print(f"Ties: {scores['Tie']}")
            print("---------------------")
            
        elif choice == '3':
            confirm = input("Are you sure you want to clear history? (y/n): ")
            if confirm.lower() == 'y':
                score_manager.clear_scores()
                print("History cleared.")
            
        elif choice == '4':
            print("Thanks for playing! Final Scores:")
            scores = score_manager.get_total_scores()
            print(f"{player_name}: {scores['Player']} | Computer: {scores['Computer']} | Ties: {scores['Tie']}")
            break
            
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
