import random

def play_hangman():
    # 1. Predefined list of 5 words
    word_bank = ["python", "coding", "intern", "script", "camera"]
    
    # Select a random word from the list
    chosen_word = random.choice(word_bank)
    
    # Create hidden progress tracker (e.g., ['_', '_', '_', '_', '_', '_'])
    word_display = ["_"] * len(chosen_word)
    
    # Game rules / limits
    attempts_left = 6
    guessed_letters = []

    print("Welcome to Hangman!")
    print("Try to guess the secret word.")
    
    # 2. Main game loop
    while attempts_left > 0 and "_" in word_display:
        print("\nWord: " + " ".join(word_display))
        print(f"Attempts remaining: {attempts_left}")
        print(f"Guessed letters: {', '.join(guessed_letters)}")
        
        # Get user guess
        guess = input("Guess a letter: ").lower().strip()
        
        # Validation: Check if the input is a single alphabet letter
        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single, valid letter.")
            continue
            
        # Validation: Check if they already guessed it
        if guess in guessed_letters:
            print("You already guessed that letter!")
            continue
            
        # Add letter to guessed list
        guessed_letters.append(guess)
        
        # 3. Check if guess is correct (if-else logic)
        if guess in chosen_word:
            print(f"Good job! '{guess}' is in the word.")
            # Reveal the correct letter in all its matching positions
            for index, letter in enumerate(chosen_word):
                if letter == guess:
                    word_display[index] = guess
        else:
            print(f"Sorry, '{guess}' is not in the word.")
            attempts_left -= 1

    # 4. Game Over evaluation
    print("\n====================")
    if "_" not in word_display:
        print(f"Congratulations! You won! The word was: '{chosen_word}'")
    else:
        print(f"Game Over! You ran out of attempts. The word was: '{chosen_word}'")
    print("====================")

# Run the game
if __name__ == "__main__":
    play_hangman()