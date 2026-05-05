import random

print("Welcome to the Number Guessing Game!")

print("Choose a difficulty:")
print("1. Easy (10 tries)")
print("2. Medium (7 tries)")
print("3. Hard (5 tries)")

choice = input("Enter level : ")

if choice == "1":
    attempts = 10
elif choice == "2":
    attempts = 7
elif choice == "3":
    attempts = 5
else:
    print("Invalid choice. Defaulting to Easy.")
    attempts = 10


number = random.randint(1, 100)

print("\nI have chosen a number between 1 and 100.")
print(f"You have {attempts} attempts to guess it!")

tries = 0

while tries < attempts:
    guess = int(input("\nEnter your guess: "))
    tries += 1
    remaining = attempts - tries

    if guess == number:
        print(f" Correct! You guessed the number in {tries} tries.")
        break
    elif guess > number:
        print("Too High!")
    else:
        print("Too Low!")

    
    if tries == 3:
        if number % 2 == 0:
            print("Hint: The number is even.")
        else:
            print("Hint: The number is odd.")

    if remaining > 0:
        print(f"Attempts left: {remaining}")
    else:
        print(f"\n Game Over! The number was {number}.")
