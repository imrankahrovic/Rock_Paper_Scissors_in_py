import random

print("You are playing rock, paper, scissors \n Rules are: \n" 
      + "Rock vs Paper -> Paper wins \n"
      + "Rock vs Scissors -> Rock wins \n"
      + "Paper vs Scissors -> Scissors wins \n")

while True:
    print("Enter your choice \n 1 - Rock \n 2 - Paper \n 3 - Scissors \n")

    choice = int(input("Enter your choice: "))

    while choice > 3 or choice < 1:
        choice = int(input("Enter valid choice: "))
    
    if choice == 1:
        choiceName = 'Rock'
    elif choice == 2:
        choiceName = 'Paper'
    else:
        choiceName = 'Scissors'
    
    print(f"User choice is:{choiceName}")
    print("Now is computers turn")

    compChoice = random.randint(1, 3)

    if compChoice == 1:
        compChoiceName = 'Rock'
    elif compChoice == 2:
        compChoiceName = 'Paper'
    else:
        compChoiceName = 'Scissors'
        
    print(f"Computer choice: {compChoiceName}")
# Determine the winner and print result
    if choice == 1 and compChoice == 1:
        print("it's a Tie")
    elif choice == 1 and compChoice == 2:
        print("Computer wins")
    elif choice == 1 and compChoice == 3:
        print("You win")
    elif choice == 2 and compChoice == 2:
        print("it's a Tie")
    elif choice == 2 and compChoice == 1:
        print("Computer wins")
    elif choice == 2 and compChoice == 3:
        print("You win")
    elif choice == 3 and compChoice == 3:
        print("it's a Tie")
    elif choice == 3 and compChoice == 1:
        print("Computer wins")
    elif choice == 3 and compChoice == 2:
        print("You win")

    exitInput = str(input("If you wont to exit enter (q): "))
    if exitInput == 'q':
        break
    else:
        continue

print("See you next time!")