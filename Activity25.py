import random
import math

while True:
    user_action=input("Enter a choice (rock, paper, scissors) : ")
    possible_actions=["rock", "paper", "scissors"]
    computer_action=random.choice(possible_actions)
    print(f"\nYou chose {user_action}, and computer chose {computer_action}.\n")
    if user_action==computer_action:
        print(f"Both players chose {user_action}. It's a tie!")
    elif user_action=="rock":
        if computer_action=="scissors":
            print(f"Rock smashes the scissors. You win!")
        else:
            print(f"Paper covers rock. You lose.")
    elif user_action=="paper":
        if computer_action=="rock":
            print(f"Paper covers the rock. You win!")
        else:
            print(f"Scissors cuts the paper. You lose.")
    elif user_action=="scissors":
        if computer_action=="paper":
            print(f"Scissors cuts the paper. You win!")
        else:
            print(f"Roch smashes the scissors. You lose.")

    play_again=input("Play again? (y/n): ")
    if play_again != "y":
        break


playing=True
number=random.randint(0,20)
print("I will generate a number from 0 to 20, and you have to guess the number one digit at a time.")
while playing:
    guess=int(input("Give me your best guess="))
    if number==guess:
        print("You win the game! What a lucky guess!")
        print("The number was", number)
        break
    else:
        print("Your guess wasn't quite right. Try again. \n")



print("The Floor and Ceiling value of 23.56 are: " + str(math.ceil(23.56)) + ", " + str(math.floor(23.56)))
x = 10
y = -15
print("The value of x after copying the sign from y is: " + str(math.copysign(x,y)))
print("Absolute value of -96 and 56 are: " + str(math.fabs(-96)) + ", " + str(math.fabs(56)))
print("The GCD of 24 and 56: " + str(math.gcd(24,56)))
