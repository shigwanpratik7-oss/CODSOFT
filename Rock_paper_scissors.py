import random

choices = ["rock", "paper", "scissors"]

while True:
    user = input("Enter rock, paper, or scissors: ").lower()
    computer = random.choice(choices)

    print("Computer chose:", computer)

    if user == computer:
        print("It's a tie!")
    elif user == "rock" and computer == "scissors":
        print("You win!")
    elif user == "scissors" and computer == "paper":
        print("You win!")
    elif user == "paper" and computer == "rock":
        print("You win!")
    elif user in choices:
        print("You lose!")
    else:
        print("Invalid input!")

    again = input("Play again? (yes/no): ").lower()
    if again != "yes":
        break
