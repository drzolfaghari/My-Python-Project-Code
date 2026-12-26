import random

choices = ["rock", "paper", "scissors"]

user_score = 0
computer_score = 0

while True:
    user_choice = input("Enter your choice: ").lower()

    if user_choice == "q":
        break

    if user_choice not in choices:
        print("Invalid choice")
        continue

    computer_choice = random.choice(choices)

    if user_choice == computer_choice:
        print("It's a tie")

    elif (
        (user_choice == "rock" and computer_choice == "scissors")
        or (user_choice == "scissors" and computer_choice == "paper")
        or (user_choice == "paper" and computer_choice == "rock")
    ):
        user_score += 1
    else:
        print("Computer wins!")
        computer_score += 1

    print(f"Your score: {user_score} and computer score: {computer_score}")