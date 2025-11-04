import random, os, time
from colorama import Fore, Style
try:
        from word import words, hangman
except(ModuleNotFoundError):
    os.system('cls' if os.name == 'nt' else 'clear')
    print(Fore.YELLOW + "Can't find word.py, make sure file is installed!"+Style.RESET_ALL)

# clear screen func
def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

# guess func
def get_user_guess(used_letters):
    while True:
        # prompt user to guess a letter   
        try:
            guess = input("Guess a letter: ").lower()
        except (KeyboardInterrupt, EOFError):
            clear_screen()
            print("\nYou stopped the game. Goodbye!")
            time.sleep(3)
            clear_screen()
            exit()
        clear_screen()
        # input validation
        # if you enter more than one letter or is not alphabetical character
        if len(guess) != 1 or not guess.isalpha():
            print("\nThat's not a valid character, try again!")
            continue
        elif guess in used_letters:
            print("\nYou've already guessed that letter, try again!")
            continue
        else:
            return guess
    

# display func
def update_display(secret_word, display_word, guess):
    for i, letter in enumerate(secret_word):
        if letter == guess:
            display_word[i] = guess

# gamestate func
def game_state(incorrect_guesses, display_word, used_letters):
    # if guess is not in the word hangman is built step by step
    print(Fore.BLUE + hangman[incorrect_guesses] + Fore.RESET)  # display current hangman state
    
    # draw blank lines for every letter in the word
    print(f"\nCurrent word:", Fore.WHITE + Style.DIM + ' '.join(display_word) + Style.RESET_ALL)
    # show guessed letters
    if bool(used_letters):
        print(f"Guessed letters: ",  Fore.LIGHTBLACK_EX + Style.DIM + ' '.join(sorted(used_letters)) + Style.RESET_ALL)

# play func 
def play_game():
    used_letters = set()
    secret_word = random.choice(words).lower()
    correct_letters = set(secret_word)
    display_word = ['_' for _ in secret_word]
    incorrect_guesses = 0 # determines how much of the hangman is drawn
    #welcome
    print("\n=====================\n Welcome To Hangman!\n=====================\n")
    # keep prompting user to guess a letter until word is guessed or hangman is completed
    while incorrect_guesses < 6 and '_' in display_word:
        game_state(incorrect_guesses, display_word, used_letters)
        guess = get_user_guess(used_letters)
        used_letters.add(guess)
    # if guessed letter is in the secret word replaces place in line
        if guess in correct_letters:
            update_display(secret_word, display_word, guess)
        else:
            # print("\n try again!")
            incorrect_guesses += 1
    # win if correct word guessed
    if '_' not in display_word:
        print(f"\nCongratulations! You guessed the word " + Fore.YELLOW + Style.BRIGHT + str(secret_word) + Style.RESET_ALL +" correctly!")
    else:
        clear_screen()
        print(hangman[6],Fore.RED +"\nGame over!\n" + Fore.RESET + f"Word was: {secret_word}")
    

# main
def main():
    while True:
        play_game()
        try:
            again = input("\nPlay again? (" + Fore.GREEN + "y" + Fore.RESET + "/" + Fore.RED + "n" + Fore.RESET + "): ").lower()
        except (KeyboardInterrupt, EOFError):
            clear_screen()
            print("\nYou stopped the game. Goodbye!")
            time.sleep(3)
            clear_screen()
            exit()
        if again != 'y':
            clear_screen()
            print('\nThanks for playing!')
            time.sleep(3)
            clear_screen()
            break
        clear_screen()

if __name__ == '__main__':
    main()