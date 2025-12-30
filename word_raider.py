"""
Word Raider - A Word Guessing Game
Simple word guessing game where you try to guess a 5-letter word
"""

import random

def print_welcome():
    """Print welcome message"""
    print("\n" + "="*50)
    print("           WORD RAIDER GAME")
    print("="*50)
    print("\nWelcome to Word Raider!")
    print("Try to guess the 5-letter word in 6 attempts.\n")
    print("After each guess, you'll see:")
    print("  [+] = Correct letter in correct position")
    print("  [?] = Correct letter in wrong position")
    print("  [-] = Letter not in the word\n")
    print("="*50 + "\n")


def load_words():
    """Load words from file"""
    try:
        file = open('words.txt', 'r')
        words = []
        for line in file:
            word = line.strip()
            if word:
                words.append(word.upper())
        file.close()
        return words
    except:
        print("Error: Could not find words.txt file!")
        return []


def get_random_word(words):
    """Pick a random word from the list"""
    return random.choice(words)


def check_guess(guess, target):
    """Check the guess and give feedback"""
    feedback = ""
    
    # Make a copy of target to track used letters
    target_letters = list(target)
    guess_letters = list(guess)
    result = [''] * 5
    
    # First check for exact matches
    for i in range(5):
        if guess_letters[i] == target_letters[i]:
            result[i] = '[+]'
            target_letters[i] = None
            guess_letters[i] = None
    
    # Then check for wrong position
    for i in range(5):
        if guess_letters[i] != None:
            if guess_letters[i] in target_letters:
                result[i] = '[?]'
                # Mark this letter as used
                for j in range(5):
                    if target_letters[j] == guess_letters[i]:
                        target_letters[j] = None
                        break
            else:
                result[i] = '[-]'
    
    # Build the feedback string
    for i in range(5):
        feedback = feedback + guess[i] + result[i] + " "
    
    return feedback


def play_game():
    """Main game function"""
    
    # Load the word bank
    word_bank = load_words()
    
    if len(word_bank) == 0:
        return
    
    print("Word bank loaded!")
    
    # Choose random word
    target_word = get_random_word(word_bank)
    
    # Game variables
    max_attempts = 6
    attempts_used = 0
    guesses = []
    won = False
    
    # For testing - uncomment to see the answer
    # print(f"(Answer: {target_word})")
    
    # Main game loop
    while attempts_used < max_attempts:
        
        # Show previous guesses
        print("\n--- GUESS HISTORY ---")
        if len(guesses) == 0:
            print("(No guesses yet)")
        else:
            for i in range(len(guesses)):
                print(f"{i+1}. {guesses[i]}")
        
        print(f"\nAttempts: {attempts_used}/{max_attempts}")
        print("-" * 50)
        
        # Get user input
        guess = input("\nEnter your 5-letter guess: ").strip().upper()
        
        # Validate the guess
        # Check if empty
        if guess == "":
            print("Error: Please enter a word!")
            continue
        
        # Check if 5 letters
        if len(guess) != 5:
            print("Error: Word must be 5 letters!")
            continue
        
        # Check if only letters
        if not guess.isalpha():
            print("Error: Only letters allowed!")
            continue
        
        # Check if word is in word bank
        if guess not in word_bank:
            print("Error: Word not in word bank!")
            continue
        
        # Check if already guessed
        already_guessed = False
        for old_guess in guesses:
            if guess in old_guess:
                already_guessed = True
                break
        
        if already_guessed:
            print("Error: You already guessed that word!")
            continue
        
        # Valid guess - check it
        feedback = check_guess(guess, target_word)
        guesses.append(feedback)
        attempts_used = attempts_used + 1
        
        # Check if won
        if guess == target_word:
            won = True
            break
    
    # Game over - show results
    print("\n" + "="*50)
    print("--- FINAL RESULTS ---")
    for i in range(len(guesses)):
        print(f"{i+1}. {guesses[i]}")
    print("="*50)
    
    if won:
        print(f"\n*** YOU WON! ***")
        print(f"You guessed '{target_word}' in {attempts_used} attempts!")
    else:
        print(f"\n*** GAME OVER ***")
        print(f"The word was: {target_word}")
    
    print()


def main():
    """Main program"""
    
    print_welcome()
    
    # Game loop
    playing = True
    while playing:
        play_game()
        
        # Ask to play again
        print("="*50)
        answer = input("Play again? (y/n): ").strip().lower()
        
        if answer == 'y' or answer == 'yes':
            print("\nStarting new game...\n")
        else:
            print("\nThanks for playing!")
            playing = False


# Run the game
if __name__ == "__main__":
    main()
