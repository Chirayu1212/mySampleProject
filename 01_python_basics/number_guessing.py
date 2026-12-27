import random

secret_number = random.randint(1, 100)
guess = 0
attempts = 0
while guess != secret_number and attempts < 3:
    attempts += 1
    guess = int(input("Guess between a number 1 to 100: "))
    if guess < 1 or guess > 100:
        print("Invalid input. Try again.")
        continue

    if guess == secret_number:
        print("Congratulations! You guessed the number!")
    elif guess > secret_number:
        print("You guessed too high!")
    else:
        print("You guessed too low!")


if guess == secret_number:
    print(f"Congratulations! You guessed the number in {attempts} attempts!")
else:
    print(f"Sorry, you guessed the number in {attempts} attempts!")
    print(f"{secret_number} was the secret number!")

