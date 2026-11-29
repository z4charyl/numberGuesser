import random, sys

while True:
    randomNumber = random.randint(1, 100)

    for guesses in range(7):
        numberGuess = int(input("Enter your number guess 1-100: "))
        if numberGuess > randomNumber:
            print(f"too big! you have {6 - guesses} tries left!")
        elif numberGuess < randomNumber:
            print(f"too small! you have {6 - guesses} tries left!")
        elif numberGuess == randomNumber:
            print(f"you got it, after {guesses} tries!")
            sys.exit()

    print(f"you ran out of tries! the number was {randomNumber}")
    playAgain = input("care to play again? y/n: ")
    if playAgain != "y":
        print("goodbye!")
        break