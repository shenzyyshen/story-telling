#Create a “Guessing Game”!
#For each game, select a random number from 1 to 9 (inclusive).
# The player has three attempts to guess the number. Inform the player if they win or lose.
#Extra
#After each guess, “throw a dice” by selecting a number from 1 to 6 (inclusive).
#If the “dice” shows 5 or 6, the player gets another attempt to guess the number.
# Inform the player of the dice results.


import random

def guessing_game():
    secret_number = random.randint(1, 9)
    attempts =3

#display
    print("welcome to the guessing game!")
    print("i have selected a number between 1 and 9. can you guess it?")
#enter guess
    for attempt in range(attempts):
        guess = int(input("Enter your guess: "))

        if guess == secret_number:
            print("Congratulations, guessed right!")
        else: print("Sorry, guessed wrong. try again.")
        attempts -= 1
        if attempts == 0:
            print("Sorry, you ran out of guesses, you lose.")

guessing_game()



