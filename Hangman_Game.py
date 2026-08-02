# Task 1: Hangman Game
# Developed by: Vaddi Manikanta 
# Import libiraries
import random
# predefined words
words = [
    "python",
    "apple",
    "orange",
    "banana",
    "grapes",
    "computer",
    "keyboard",
    "monitor",
    "programming",
    "developer"
]
def play_game():
    # Randomly choose a word
    secret_word = random.choice(words)

    # Create display with underscores
    display = ["_"] * len(secret_word)

    # Number of wrong attempts
    attempts = 6

    # Store guessed letters
    guessed_letters = []

    print("\n=======================")
    print("      HANGMAN GAME")
    print("=======================")

    # Main game loop
    while attempts > 0:

        print("\nWord:", " ".join(display))
        print("Remaining Attempts:", attempts)
        print("Guessed Letters:", ", ".join(guessed_letters))

        # Take input from user
        guess = input("Enter a letter: ").lower()

        # Validate input from given user
        if len(guess) != 1 or not guess.isalpha():
            print("Please enter only one alphabet.")
            continue

        # Check repeated guessed letters
        if guess in guessed_letters:
            print("You already guessed that letter.")
            continue

        guessed_letters.append(guess)
        # Correct guess
        if guess in secret_word:

            for index in range(len(secret_word)):
                if secret_word[index] == guess:
                    display[index] = guess

            print("Correct Guess!")

        else:
            attempts -= 1
            print("Wrong Guess!")

        # Win condition displays
        if "_" not in display:
            print("\nCongratulations!")
            print("You guessed the word:", secret_word.upper())
            return

    # Lose condition displays
    print("\nGame Over!")
    print("The word was:", secret_word.upper())

# Main Program
while True:

    play_game()
    choice = input("\nDo you want to play again? (yes/no): ").lower()

    if choice != "yes":
        print("\nThank you for playing!")
        break
