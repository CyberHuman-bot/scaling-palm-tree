import random

computer = random.choice(['rock',"paper","scissor"])
user = int(input("Choose a item 1.Rock 2.Paper 3.Scissors enter the corresponding number : "))
print("Computer chose ", computer , "You chose", user)
if (computer == "rock" and user == 1) or (computer == "paper" and user == 2) or (computer == "scissors" and user == 3):
    print("Its a tie")
elif (computer == "rock" and user == 2) or (computer == "paper" and user == 3) or (computer == "scissors" and user == 1):
    print("User wins")
else :
    print("Computer wins")