import random


def number_game():
    # 1. Pick a random number from 1 to 100
    secret = random.randint(1, 100)
    tries = 0

    print("Hello! Welcome to the number game.")
    print("I picked a number from 1 to 100. Can you find it?")

    # 2. Start the game loop
    while True:
        try:
            # Ask the user for a number
            guess = int(input("What is your guess? "))
            tries += 1

            # 3. Check the guess
            if guess < secret:
                print("Too low! Go up.")
            elif guess > secret:
                print("Too high! Go down.")
            else:
                print(
                    f"Good job! You won! The number was {secret}. You tried {tries} times."
                )
                break  # Stop the game

        except ValueError:
            # 4. If the user types words instead of a number
            print("Please type only a number!")


# Start the game
number_game()