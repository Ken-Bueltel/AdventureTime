import time
from random import choice as random_choice

# Create tracker for inventory
inventory = []

def scroll_print(text):
    # Prints the text with a slight delay
    print(text)
    time.sleep(1)

def game_over(reason):
    scroll_print(f"\nGAME OVER: {reason}")
    play_again = input("Do you want to play again? (y/n): ").strip().lower()
    if play_again == "y":
        start_game()
    else:
        scroll_print("Thanks for playing!")

def start_game():
    global inventory
    inventory = []

    scroll_print("--- Act 1: The Beach ---")
    scroll_print("You wake up on the beach with sand in your hair and mouth, listening to the crashing waves.")
    scroll_print("To your left, you see a dense jungle. To your right, you see the shoreline.")

    player_choice = input("Do you explore the 'jungle' or walk along the 'shoreline'? ").strip().lower()
    if player_choice == "jungle":
        jungle_scene()
    elif player_choice == "shoreline":
        shoreline_scene()
    else:
        scroll_print("Dazed and confused, you wander into the ocean...")
        game_over("You drowned because you couldn't make up your mind.")

def jungle_scene():
    scroll_print("--- Act 2: The Jungle ---")
    scroll_print("The dense canopy of the jungle blocks out most of the sunlight.")
    scroll_print("You hear a low growl coming from the nearby bushes.")
    player_choice = input("Do you 'hide' behind a tree or 'run' back to the beach? ").strip().lower()
    if player_choice == "hide":
        scroll_print("You squeeze behind a massive palm tree.")
        scroll_print("Suddenly, a jaguar steps onto the trail, sniffs the area, and leaves.")
        scroll_print("On the ground in front of you, you find a sharp stone and put it in your pocket.")
        inventory.append("sharp stone")
        climax_scene()
    elif player_choice == "run":
        scroll_print("You run back to the beach, tripping over a root.")
        game_over("The jaguar caught up to you.")
    else:
        game_over("You froze in fear and became an easy snack.")

def shoreline_scene():
    scroll_print("--- Act 2: The Shoreline ---")
    scroll_print("You walk for miles and find a shipwreck near the reef.")
    player_choice = input("Do you 'swim' to the wreckage or keep 'walking'? ").strip().lower()
    if player_choice == "swim":
        scroll_print("You swim out to the wreckage and explore the captain's cabin.")
        scroll_print("On the floor in the corner is a rusty cutlass.")
        inventory.append("rusty cutlass")
        climax_scene()
    elif player_choice == "walking":
        scroll_print("You keep walking until the tide rises and traps you against the rocks.")
        game_over("You were stranded with no way back.")
    else:
        game_over("You hesitate too long and the opportunity passes.")

def climax_scene():
    scroll_print("--- Act 3: The Escape ---")
    scroll_print("As night falls, a crew of hostile scavengers lands on the beach.")
    scroll_print("They haven't seen you yet; however, they are blocking the only way off the beach.")

    # Check inventory for branching endings
    if "rusty cutlass" in inventory:
        scroll_print("With your rusty cutlass in hand, you sneak up on the guard, hijack their boat, and sail away.")
        scroll_print("CONGRATULATIONS!!! You've escaped the island.")
    elif "sharp stone" in inventory:
        scroll_print("You try throwing your sharp stone to distract them; however, it hits a metal pan with a loud clang.")
        game_over("The scavengers surrounded you and you were captured.")
    else:
        game_over("Defenseless and empty-handed, you couldn't bypass the scavengers.")

# Trigger the game to start when the script is run
if __name__ == "__main__":
    start_game()

