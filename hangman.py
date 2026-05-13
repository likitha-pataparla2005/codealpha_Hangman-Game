import random

# List of 5 predefined animal names
animals = [
    "tiger",
    "zebra",
    "rabbit",
    "monkey",
    "dolphin"
]

# Hangman stages
hangman_stages = [
    """
     -----
     |   |
         |
         |
         |
         |
    =========
    """,
    """
     -----
     |   |
     O   |
         |
         |
         |
    =========
    """,
    """
     -----
     |   |
     O   |
     |   |
         |
         |
    =========
    """,
    """
     -----
     |   |
     O   |
    /|   |
         |
         |
    =========
    """,
    """
     -----
     |   |
     O   |
    /|\\  |
         |
         |
    =========
    """,
    """
     -----
     |   |
     O   |
    /|\\  |
    /    |
         |
    =========
    """,
    """
     -----
     |   |
     O   |
    /|\\  |
    / \\  |
         |
    =========
    """
]

def play_game():

    # Randomly select animal
    secret_animal = random.choice(animals)

    guessed_letters = []
    attempts = 6

    print("\n🎮 Welcome to Hangman Game!")
    print("Guess the animal name.")
    print("You have 6 wrong attempts.\n")

    while attempts > 0:

        # Display hangman
        print(hangman_stages[6 - attempts])

        # Display hidden animal
        display_name = ""

        for letter in secret_animal:
            if letter in guessed_letters:
                display_name += letter + " "
            else:
                display_name += "_ "

        print("Animal:", display_name)

        # Win condition
        if "_" not in display_name:
            print("\n🎉 Congratulations!")
            print("You guessed correctly:", secret_animal)
            break

        # User input
        guess = input("\nEnter a letter: ").lower()

        # Input validation
        if len(guess) != 1 or not guess.isalpha():
            print("⚠️ Enter only one alphabet letter.")
            continue

        # Already guessed check
        if guess in guessed_letters:
            print("⚠️ You already guessed that letter.")
            continue

        guessed_letters.append(guess)

        # Correct or wrong guess
        if guess in secret_animal:
            print("✅ Correct Guess!")
        else:
            attempts -= 1
            print("❌ Wrong Guess!")
            print("Remaining Attempts:", attempts)

    # Lose condition
    if attempts == 0:
        print(hangman_stages[6])
        print("\n💀 Game Over!")
        print("The correct animal was:", secret_animal)


# Main game loop
while True:

    play_game()

    choice = input("\nDo you want to play again? (yes/no): ").lower()

    if choice != "yes":
        print("\n👋 Thanks for playing!")
        break