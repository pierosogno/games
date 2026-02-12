import random

def play():
    number = random.randint(1, 100)
    max_attempts = 7
    print("\n🎯 NUMBER GUESSING GAME 🎯")
    print(f"I'm thinking of a number between 1 and 100.")
    print(f"You have {max_attempts} attempts. Let's go!\n")

    for attempt in range(1, max_attempts + 1):
        remaining = max_attempts - attempt
        try:
            guess = int(input(f"Attempt {attempt}/{max_attempts} 👉 Your guess: "))
        except (ValueError, EOFError):
            print("⚠️  Please enter a valid number!\n")
            continue

        if guess == number:
            print(f"\n🎉🎉🎉 YOU GOT IT! The number was {number}! 🎉🎉🎉")
            if attempt == 1:
                print("🤯 First try?! Are you a mind reader?!")
            elif attempt <= 3:
                print("🔥 Incredible! You're on fire!")
            elif attempt <= 5:
                print("💪 Nice work! Well played!")
            else:
                print("😅 Phew! That was a close one!")
            return
        elif guess < number:
            print(f"📈 Too low! Go higher!", end="")
        else:
            print(f"📉 Too high! Go lower!", end="")

        if remaining > 0:
            print(f" ({remaining} {'attempt' if remaining == 1 else 'attempts'} left)\n")
        else:
            print()

    print(f"\n💀 Game over! The number was {number}.")
    print("🧠 Better luck next time! You'll get it!\n")

if __name__ == "__main__":
    play()
    while input("🔄 Play again? (y/n): ").strip().lower() == "y":
        play()
    print("👋 Thanks for playing! See you next time!\n")
