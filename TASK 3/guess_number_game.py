import random

secret_number = random.randint(1, 100)
guess = 0
attempts = 0

print("Welcome to Guess the Number Game!")
print("I am thinking of a number between 1 and 100.")

while guess != secret_number:
    guess = int(input("Enter your guess: "))
    attempts = attempts + 1

    if guess < secret_number:
        print("Too low! Try again.")
    elif guess > secret_number:
        print("Too high! Try again.")
    else:
        print("Congratulations! You guessed the number correctly.")
        print("Number of attempts:", attempts)