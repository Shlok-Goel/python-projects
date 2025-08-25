import random

choice = True
while choice:
    answer = input("Do you wanna roll a dice? (y/n): ")
    if answer == "y" or answer == "Y":
        die1 = random.randint(1, 6)
        die2 = random.randint(1, 6)
        print(f"{die1},{die2}")
    elif answer == "n" or answer == "N":
        print("Thanks for playing!")
        choice = False
    else:
        print("Invalid response")
