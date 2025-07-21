import random


def getHumanInput():
    while True:
        human_choice = input("pick rock, paper or scissor: ")
        
        if human_choice.lower() not in ["r","p","s","q"]:
            print("not a valid input, must be r, p, s or q")
            
        if human_choice.lower() in ["r","p","s","q"]:
            break
    return human_choice.lower()

def getComputerInput():
    computer_choices = ["r", "p", "s"]
    
    random_number = random.randint(0, 2)
    return computer_choices[random_number]

options_dict = {
    "r": "Rock",
    "p": "Paper",
    "s": "Scissors"
}

user_score = 0
computer_score = 0
while True:
    user_choice = getHumanInput()
    computer_choice = getComputerInput()
    # if player quits
    if user_choice == "q":
        if user_score > computer_score:
            print(f"the final score is {user_score} : {computer_score}, you Win gg")
            break
        elif user_score == computer_score:
            print(f"the final score is {user_score} : {computer_score}, its a draw gg")
            break
        elif user_score < computer_score:
            print(f"the final score is {user_score} : {computer_score}, the computer won gg")
            break
        
        
    # if a draw
    if user_choice == computer_choice:
        print(f"User: {options_dict[user_choice]}, computer: {options_dict[computer_choice]}")
        print("it is a tie!")
        
        print(f"{user_score} : {computer_score}")
        print("-------------------------")
    
    # if user picks rock
    if user_choice == 'r' and computer_choice == 's':
        print(f"User: {options_dict[user_choice]}, Computer: {options_dict[computer_choice]}")
        user_score += 1
        print(f"you win")
        print(f"{user_score} : {computer_score}")
        print("-------------------------")
    elif user_choice == 'r' and computer_choice == 'p':
        print(f"User: {options_dict[user_choice]}, computer: {options_dict[computer_choice]}")
        computer_score += 1
        print("you lost")
        print(f"{user_score} : {computer_score}")
        print("-------------------------")
    
    #if user picked scissors
    if user_choice == 's' and computer_choice == 'p':
        print(f"User: {options_dict[user_choice]}, Computer: {options_dict[computer_choice]}")
        user_score += 1
        print(f"you win")
        print(f"{user_score} : {computer_score}")
        print("-------------------------")
    elif user_choice == 's' and computer_choice == 'r':
        print(f"User: {options_dict[user_choice]}, computer: {options_dict[computer_choice]}")
        computer_score += 1
        print("you lost")
        print(f"{user_score} : {computer_score}")
        print("-------------------------")
        
    # if user picked paper
    if user_choice == 'p' and computer_choice == 'r':
        print(f"User: {options_dict[user_choice]}, Computer: {options_dict[computer_choice]}")
        user_score += 1
        print(f"you win")
        print(f"{user_score} : {computer_score}")
        print("-------------------------")
    elif user_choice == 'p' and computer_choice == 's':
        print(f"User: {options_dict[user_choice]}, computer: {options_dict[computer_choice]}")
        computer_score += 1
        print("you lost")
        print(f"{user_score} : {computer_score}")
        print("-------------------------")
        