import random

def play_hangman():
    
    word_list = ["hangman", "church", "prayer", "charger", "chair"]

    # This variable is for selecting random word from word_list
    chosen_word = random.choice(word_list).lower()

    # Number of guesses attempt a user has
    attempts = 6
    # Gussesses letter a user has made, will be stored in this list
    guessed_letters = []
    # To display_word as underscores with same length as chosen_word
    display_word = ["_"] * len(chosen_word)

    print("Welcome to Hangman!")

    print(f"The word has {len(chosen_word)} letters.")

    # WHILE loop to continue until attempts run out or word is guessed
    while attempts > 0 and "_" in display_word:
        # Display current display_word
        print("\n" + " ".join(display_word))
        # Display attempts remaining
        print(f"Attempts remaining: {attempts}")
        # Display guessed_letters
        print(f"Guessed letters: {', '.join(sorted(guessed_letters))}")

        # Prompt user to enter a letter 
        user_input = input("Guess a letter: ").lower()

        # If user_input is not a single letter,not a letter OR already in guessed_letters:
        if len(user_input) != 1 or not user_input.isalpha():
            # Display “Invalid input or letter already guessed”
            print("Invalid input. Please enter a single letter.")
            # Continue to next loop iteration
            continue
        elif user_input in guessed_letters:
            print(f"You've already guessed the letter '{user_input}'.")
            continue

        # Add user_input to guessed_letters
        guessed_letters.append(user_input)

        # IF user_input is in chosen_word:
        if user_input in chosen_word:
            # Update display_word to reveal positions of user_input
            for i in range(len(chosen_word)):
                if chosen_word[i] == user_input:
                    display_word[i] = user_input
            # Displays “Correct guess!”
            print(f"Correct guess! '{user_input}' is in the word.")
        # ELSE:
        else:
            # Reduce attempts by 1
            attempts -= 1
            # DISPLAY “Wrong guess!”
            print(f"Wrong guess! '{user_input}' is not in the word.")

    # When display_word is fully guessed:
    if "_" not in display_word:
        print("\nCongratulations, you won!")
        print(f"The word was: {chosen_word}")
 
    else:
        # Displays “Game over! The word was: chosen_word”
        print("\nGame over! You've run out of attempts.")
        print(f"The word was: {chosen_word}")

if __name__ == "__main__":
    play_hangman()
