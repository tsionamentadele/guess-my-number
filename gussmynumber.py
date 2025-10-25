import random

def main():
    while True:
        play_game()
        print("Thanks for playing!")

        while True:
            play_again = input("Do you want to play again? (yes/no): ").strip().lower()
            if play_again=='yes':
                break
            elif play_again=='no':
                print("Goodbye!")
                return
            else:
                print("Invalid input. Please enter 'yes' or 'no'.")


def play_game():
    number_to_guess = random.randint(1, 100)
    attempts=0

    print("Welcome to 'Guess My Number'!")
    print("I'm thinking of a number between 1 and 100.")
    
    while True:
        try:
            guess=int(input("Take a guess: "))
            attempts+=1

            if guess < 1 or guess > 100:
                print("Please guess a number within the range of 1 to 100.")
                continue

            if guess < number_to_guess:
                print("Your guess is too low.")
            elif guess > number_to_guess:
                print("Your guess is too high.")
            else:
                print(f"Congratulations! You've guessed the number {number_to_guess} in {attempts} attempts.")
                return
        except ValueError:
            print("Invalid input. Please enter a valid integer.")

if __name__ == "__main__":
    main()