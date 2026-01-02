import random
computer = random.randint(1,100)
while True:
    user = int(input("Guess a number from 1-100 : "))
    if user == computer :
        print("You guessed it correct")
        break
    else :
        print("Try again!")
        pass