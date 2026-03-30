import random

def game():
    choices = ["rock", "paper", "scissors"]

    user_score = 0
    comp_score = 0

    for i in range(3):   # 3 rounds
        print("\nRound:", i + 1)

        user = input("rock, paper, scissors: ").lower()
        computer = random.choice(choices)

        print("Computer chose:", computer)

        if user == computer:
            print("Draw!")

        elif (user == "rock" and computer == "scissors") or \
             (user == "scissors" and computer == "paper") or \
             (user == "paper" and computer == "rock"):
            print("YOU WIN THIS ROUND!")
            user_score += 1

        else:
            print("YOU LOSE THIS ROUND!")
            comp_score += 1

    print("\nFinal Score:")
    print("You:", user_score)
    print("Computer:", comp_score)

    if user_score > comp_score:
        print("🏆 YOU WON THE GAME!")
    elif user_score < comp_score:
        print("💀 COMPUTER WON!")
    else:
        print("🤝 IT'S A DRAW!")

# replay system
while True:
    game()

    again = input("\nPlay again? (yes/no): ").lower()
    if again != "yes":
        print("Thanks for playing 👋")
        break