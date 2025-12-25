import random

def number_guessing_game():
    # Generate a random number between 1 and 100 (inclusive)
    secret_number = random.randint(1, 100)
    guess = None
    attempts = 0
    print("Welcome to the Number Guessing Game!")
    print("I have picked a number between 1 and 100. Try to guess it.")

    while guess != secret_number:
        try:
            # Get user input
            guess = int(input("Enter your guess: "))
            attempts += 1

            # Check the guess against the secret number
            if guess < secret_number:
                print("Too low! Try again.")
            elif guess > secret_number:
                print("Too high! Try again.")
            else:
                print(f"Congratulations! You guessed the number in {attempts} attempts.")
                break # Exit the loop when the guess is correct

        except ValueError:
            # Handle cases where the user enters something that is not a valid integer
            print("Invalid input. Please enter a valid integer.")

# Run the game
if __name__ == "__main__":
    number_guessing_game()
