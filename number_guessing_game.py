import random
def valid_name():
    while True:
        name = input("Enter your name:").strip()
        if name.replace(" ", "").isalpha():
            return name
        print("Please Enter valid name")   

def valid_option(name):
    while True:
        option = input("Enter you choice:").strip().lower()
        if option not in ["easy", "medium", "hard"]:
            print(f"{name} Please Enter valid option") 
        else:
            return option
        
def valid_guess(name, chance):
    while True:
        guess = input(f"{name} Enter a number between 1-100. you have {chance} chance:")
        try:
            guess = int(guess)
        except ValueError:
            print(f"{name} Please Enter a number")
            continue
        if guess >= 1 and guess <= 100:
            return guess
        else:
            print(f"{name} Please Enter number between 1-100")            

def number_guessing_game(name):
    computer_guess = random.randint(1, 100)
    print(computer_guess)
    choice = ["easy", "medium", "hard"]
    print(choice)
    option = valid_option(name)
    if option == choice[0]:
        chance = 10
    elif option == choice[1]:
        chance = 7
    else:
        chance = 5
    
    while chance > 0:
        guess = valid_guess(name, chance)
        chance -= 1
        if guess == computer_guess:
            print(f"correct guess {name}")
            break
        elif guess > computer_guess:
            print("High")
        else:
            print("Low")
    else:
        print(f"OOPS! out of chance try again later. computer_guess {computer_guess}")

name = valid_name()
while True:
    number_guessing_game(name)
    confirm = input(f"{name} Do you want to play again(y/n):")
    if confirm.strip().lower() != 'y':
        print(f"Thankyou {name} for playing")
        break
