"""A five-question animal guessing game."""

GREEN = "\033[92m"
RED = "\033[91m"
RESET = "\033[0m"

QUESTIONS = [
    ("I have a long neck and eat leaves from tall trees.", ["giraffe"], "🦒"),
    ("I am the largest animal in the ocean.", ["blue whale", "whale", "bluewhale"], "🐋"),
    ("I have black and white stripes and look like a horse.", ["zebra"], "🦓"),
    ("I carry my baby in a pouch and move by hopping.", ["kangaroo"], "🦘"),
    ("I have eight arms and can release ink to escape.", ["octopus"], "🐙"),
]

def get_guess():
    """Ask for a guess and keep asking if the player leaves it blank."""
    guess = input("Your guess: ").lower()
    while guess == "":
        print("You didn't enter anything. Try again.")
        guess = input("Your guess: ").lower()
    return guess

def play_round():
    """Show each clue, check the guess, and return the score."""
    score = 0
    number = 1
    for clue, answer, emoji in QUESTIONS:
        print(f"\nQuestion {number} of {len(QUESTIONS)}")
        print(clue + " ")
        guess = get_guess()
        if guess in answer:
            print(f"{GREEN}Correct!{RESET} {emoji}")
            score += 1
        else:
            print(f"{RED}Sorry that is incorrect{RESET}")
        number += 1
    return score

def show_results(score):
    """Display the final score and a message based on it."""
    print(f"\nFinal score: {score} out of {len(QUESTIONS)}")
    if score == len(QUESTIONS):
        print("You guessed every animal!")
    elif score >= 3:
       print("Nice job! " + "🥳" + " You know your animals.")
    else:
        print("😞 Thanks for playing! Maybe you'll have better luck next time.")

def replay():
    """Return True if the player wants another round."""
    while True:
        choice = input("Play again? (y/n): ").lower()
        if choice == "y":
            return True
        elif choice == "n":
            return False
        else:
            print("Invalid input. Enter y or n.")

def main():
    """Explain the game and run rounds until the player quits."""
    print("Welcome to Guess the Animal!")
    print("Read each clue carefully and type the name of the animal.")
    keep_playing = True
    score = 0
    while keep_playing:
        score = play_round()
        show_results(score)
        keep_playing = replay()
    print("Thanks for playing! 👋")

if __name__ == "__main__":
    main()
