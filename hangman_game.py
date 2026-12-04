import random

# List of 5 predefined words
words = ["python", "computer", "program", "coding", "developer"]

# Select a random word
word = random.choice(words)

# Store guessed letters
guessed_letters = []

# Maximum incorrect guesses
max_attempts = 6
wrong_guesses = 0

# Display hidden word
display_word = ["_"] * len(word)

print("================================")
print("       HANGMAN GAME")
print("================================")
print("Guess the word one letter at a time.")
print("You have", max_attempts, "wrong guesses.\n")

# Game loop
while wrong_guesses < max_attempts and "_" in display_word:

    print("Word:", " ".join(display_word))
    
    if guessed_letters:
        print("Guessed letters:", " ".join(guessed_letters))

    guess = input("Enter a letter: ").lower()

    # Check if input is valid
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter only one letter.\n")
        continue

    # Check if letter was already guessed
    if guess in guessed_letters:
        print("You already guessed that letter.\n")
        continue

    guessed_letters.append(guess)

    # Check whether letter is in the word
    if guess in word:
        print("Correct guess!\n")

        for i in range(len(word)):
            if word[i] == guess:
                display_word[i] = guess

    else:
        wrong_guesses += 1
        print("Wrong guess!")
        print("Remaining attempts:", max_attempts - wrong_guesses)
        print()

# Game result
if "_" not in display_word:
    print("================================")
    print("Congratulations! You won!")
    print("The word was:", word)
    print("================================")
else:
    print("================================")
    print("Game Over!")
    print("The word was:", word)
    print("================================")
    