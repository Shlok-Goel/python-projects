import random

looping = True
while looping:
    # collecting user input
    inp = input("Rock, paper, or scissors? (r/p/s): ").lower()
    userChoices = ["Rock 🪨", "Paper 📃", "Scissors ✂️"]
    if inp == "r":
        inp1 = userChoices[0]
        userIndex = 0
        print("You chose", inp1)
    elif inp == "p":
        inp1 = userChoices[1]
        print("You chose", inp1)
        userIndex = 1
    elif inp == "s":
        inp1 = userChoices[2]
        userIndex = 2
        print("You chose", inp1)
    else:
        print("Invalid response!")

    # making bot pick his choice
    choiceList = ["Rock 🪨", "Paper 📃", "Scissors ✂️"]
    randomRange = random.randrange(len(choiceList))
    botChoice = choiceList[randomRange]

    print("Bot chose ", botChoice)

    output = [userIndex, randomRange]

    # comparing output
    if userIndex == randomRange:
        print("Draw!")

    if output == [0, 2] or output == [1, 0] or output == [2, 1]:
        print("You won!")

    elif output == [2, 0] or output == [0, 1] or output == [1, 2]:
        print("You lost!")

    # loop for asking to play again
    looping2 = True
    while looping2:
        response = input("Do you wanna play again? (y/n): ").lower()

        if response == "n":
            looping = False
            looping2 = False
            print("Thanks for playing!")
        elif response != "y" and response != 'n':
            print("Invalid response")
        elif response == 'y':
            looping2 = False
