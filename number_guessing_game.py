import random

randNumber = random.randint(1, 100)
trial = 1
print("Guess a number between 1 to 100")
while True:
    try:
        guess = int(input("Type your number: \n"))
    except ValueError:
        print("Please enter a valid number")

    if guess > randNumber:
        print("Too high!")
    elif guess < randNumber:
        print("Too low!")
    elif guess == randNumber:
        print("Congratulations, you guessed the number in ", trial, " trials")
        break
    else:
        print("Invalid response.")

    trial += 1
