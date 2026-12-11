
import time
import random

#print massege with delay
def print_sleep(message, delay=2):
     print(message)
     time.sleep(delay)

#Reset the game state
def reset_game():
     global items, total_score
     items = []
     total_score = 0

 #Main function to play the game."""
def play_game():
     global items, total_score
     items = []
     total_score = 0
    
#The start of the game
     print_sleep("You stand at the edge of a mysterious forest,determined to find the legendary Amulet of Ages hidden within")
     print_sleep("it is boring lets do some adventure(:")
     print_sleep("Left Path: A narrow, overgrown trail but there somthing huge in there.")
     print_sleep("Right Path: A well-trodden path leading steadily uphill ther is a lot of things there.")

     while True:
      choice = input("What would you like to do? (1) left path, (2) right path.\n").lower()
      if choice == "1":
            enemy = ("a huge monster")
            print_sleep(f"You take the narrow, overgrown path, hoping for hidden discoveries you find a {enemy} ")
#The player should choose the item
            if "sword" in items:
                print_sleep("You defeat the enemy with your sword!")
                total_score += 10
            else:
                print_sleep("You are defeated by the enemy.")
                total_score -= 5
            break
      elif choice == "2":
            treasure = random.choice(["Sword of Ogoroth", "rock", "wood"])
            print_sleep(f"You find a {treasure} in your path")
            items.append("sword" if treasure == "Sword of Ogoroth" else treasure)
            print_sleep("You walk back out to the field.")
      else:
            print("Sorry, I don't understand that. Please try again.")
     print(f"Your total score is: {total_score}")

             # Check if game over conditions are met
     if total_score >= 20:  # Game ends if score reaches 100
            print("Game Over! You won!")
        # Optional: Display current score and turns
     play_again()

def play_again():
    """Ask the player if they want to play again."""
    while True:
        choice = input("Would you like to play again? (yes or no): ").strip().lower()
        if choice in ['yes', 'no']:
            if choice == 'yes':
                reset_game()
                play_game()
            else:
                print("Thanks for playing! Goodbye.")
                exit()
        else:
            print("Please enter 'yes' or 'no'.")
# Start the game
play_game()