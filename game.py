import random
print("Welcome to Number Guessing Game!")
while True:
    print("\nLevels: Easy, Medium, Hard")
    while True:
        level = input("Select your level: ").strip().lower()
        if level == "easy":
            chances = 10
            break
        elif level == "medium":
            chances = 5
            break
        elif level == "hard":
            chances = 3
            break
        else:
            print("Invalid level! Try again.")

    number = random.randint(1, 100)
    won = False
    print("\nGuess a number between 1 and 100.")
    attempts = 0
    while attempts < chances:
        try:
            n = int(input("Enter your number: "))
        except ValueError:
            print("Invalid input! Enter an integer.")
            continue
        if n < 1 or n > 100:
            print("Please enter a number between 1 and 100.")
            continue
        attempts += 1
        if n == number:
            print("Congrats! You won.")
            print(f"You guessed it in {attempts} attempts.")
            won = True
            break
        elif n > number:
            print("Your guess is too high.")
        else:
            print("Your guess is too low.")
        print(f"Remaining chances: {chances - attempts}")
    if not won:
        print(f"\nYou lose! The correct number was {number}.")

    again = input("\nDo you want to play again? (yes/no): ").strip().lower()
    if again != "yes":
        print("Thanks for playing!")
        break
