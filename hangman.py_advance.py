import random
import time
import os
import sys

# ANSI color codes
RED = "\033[91m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
CYAN = "\033[96m"
MAGENTA = "\033[95m"
RESET = "\033[0m"

# Hangman stages broken down for animation
HANGMAN_STEPS = [
    ["      +---+",
     "          |",
     "          |",
     "          |",
     "         ==="],

    ["      +---+",
     "      O   |",
     "          |",
     "          |",
     "         ==="],

    ["      +---+",
     "      O   |",
     "      |   |",
     "          |",
     "         ==="],

    ["      +---+",
     "      O   |",
     "     /|   |",
     "          |",
     "         ==="],

    ["      +---+",
     "      O   |",
     "     /|\\  |",
     "          |",
     "         ==="],

    ["      +---+",
     "      O   |",
     "     /|\\  |",
     "     /    |",
     "         ==="],

    ["      +---+",
     "      O   |",
     "     /|\\  |",
     "     / \\  |",
     "         ==="]
]

def clear_console():
    os.system('cls' if os.name == 'nt' else 'clear')

def animated_print(text, delay=0.03):
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(delay)
    print()

def animate_hangman(stage_index):
    """Animates the hangman drawing step by step."""
    clear_console()
    step = HANGMAN_STEPS[stage_index]
    for line in step:
        print(line)
        time.sleep(0.2)  # small delay for animation

def hangman():
    words = ["python", "hangman", "simple", "random", "coding"]
    word = random.choice(words)
    
    guessed = ["_"] * len(word)
    first_letter = word[0]
    for i, letter in enumerate(word):
        if letter == first_letter:
            guessed[i] = first_letter
    guessed_letters = [first_letter]
    
    attempts = 6
    score = 0

    # Banner
    clear_console()
    banner = f"""
{MAGENTA}
██╗  ██╗ █████╗ ███╗   ██╗ ██████╗ ███╗   ███╗
██║  ██║██╔══██╗████╗  ██║██╔═══██╗████╗ ████║
███████║███████║██╔██╗ ██║██║   ██║██╔████╔██║
██╔══██║██╔══██║██║╚██╗██║██║   ██║██║╚██╔╝██║
██║  ██║██║  ██║██║ ╚████║╚██████╔╝██║ ╚═╝ ██║
╚═╝  ╚═╝╚═╝  ╚═╝╚═╝  ╚═══╝ ╚═════╝ ╚═╝     ╚═╝
{RESET}"""
    animated_print(banner, 0.002)
    animated_print(f"{CYAN}🎮 Welcome to the Ultimate Hangman Game! 🎮{RESET}", 0.03)
    time.sleep(1)

    # Countdown
    for i in range(3, 0, -1):
        animated_print(f"{YELLOW}Game starts in {i}...{RESET}", 0.5)
        time.sleep(0.5)
    clear_console()

    animated_print(f"💡 Hint: The word starts with '{first_letter}'", 0.03)
    animate_hangman(0)
    print("Word:", " ".join(guessed))
    print("Type 'hint' to reveal a letter (costs 1 attempt).")

    while attempts > 0 and "_" in guessed:
        guess = input("\nEnter a letter or 'hint': ").lower()

        # Hint system
        if guess == "hint":
            if attempts <= 1:
                animated_print(RED + "⚠️ Not enough attempts left to use a hint!" + RESET)
                continue
            unrevealed_indices = [i for i, l in enumerate(guessed) if l == "_"]
            if unrevealed_indices:
                reveal_index = random.choice(unrevealed_indices)
                guessed[reveal_index] = word[reveal_index]
                guessed_letters.append(word[reveal_index])
                attempts -= 1
                score -= 1
                animated_print(YELLOW + f"💡 Hint used! Letter '{word[reveal_index]}' revealed. Attempts left: {attempts}" + RESET)
            animate_hangman(6 - attempts)
            print("Word:", " ".join(guessed))
            print(f"Score: {score}")
            continue

        # Input validation
        if len(guess) != 1 or not guess.isalpha():
            animated_print(RED + "⚠️ Please enter a single valid letter." + RESET)
            continue
        if guess in guessed_letters:
            animated_print(YELLOW + "⚠️ You already guessed that letter." + RESET)
            continue

        guessed_letters.append(guess)

        # Correct guess
        if guess in word:
            animated_print(GREEN + f"✅ Good job! '{guess}' is in the word." + RESET)
            score += 2
            for i, letter in enumerate(word):
                if letter == guess:
                    guessed[i] = guess
        else:
            animated_print(RED + f"❌ Sorry, '{guess}' is not in the word." + RESET)
            attempts -= 1
            score -= 1

        animate_hangman(6 - attempts)
        print("Word:", " ".join(guessed))
        print("Guessed letters:", ", ".join(guessed_letters))
        print(f"Score: {score}")
        print(f"Attempts left: {attempts}")

    if "_" not in guessed:
        animated_print(GREEN + f"\n🎉 Congratulations! You guessed the word '{word}'!" + RESET)
        animated_print(f"🏆 Final Score: {score}", 0.03)
    else:
        animated_print(RED + f"\n💀 Game Over! The word was '{word}'." + RESET)
        animated_print(f"🏆 Final Score: {score}", 0.03)

# Run the game
hangman()
