
import random

# Step 1: Create a list of words
words = [
    "python",
    "computer",
    "programming",
    "developer",
    "keyboard"
]

# Step 2: Select a random word
secret_word = random.choice(words)

# Step 3: Store guessed letters
guessed_letters = []

# Step 4: Set maximum wrong attempts
attempts = 6

# Step 5: Display game title
print("==============================")
print("       HANGMAN GAME")
print("==============================")

print("Welcome to the Hangman Game!")
print("Guess the secret word, one letter at a time.")

# Step 6: Main game loop
while attempts > 0:

    # Display the hidden word
    display_word = ""

    for letter in secret_word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("\nWord:", display_word)
    print("Remaining attempts:", attempts)

    # Check whether the player has won
    if "_" not in display_word:
        print("\nCongratulations! You won!")
        print("The word was:", secret_word)
        break

    # Get a letter from the player
    guess = input("Enter a letter: ").lower().strip()

    # Validate the input
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter only one letter!")
        continue

    # Check repeated guesses
    if guess in guessed_letters:
        print("You already guessed that letter!")
        continue

    # Store the guessed letter
    guessed_letters.append(guess)

    # Check whether the guess is correct
    if guess in secret_word:
        print("Correct guess!")
    else:
        print("Wrong guess!")
        attempts -= 1

# Step 7: Display losing message
if attempts == 0:
    print("\nGame Over!")
    print("The correct word was:", secret_word)

print("\nThank you for playing Hangman!")