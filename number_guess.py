import random
print("\n" +"="*20 + " 🎮 NUMBER GUESSING GAME " + "="*20)
def get_difficulty():
    print("1.Easy")
    print("2.Medium")
    print("3.Hard")
    game_level = int(input("choose difficulty : "))
    if game_level == 1:
        max_number = 10
        level_name = "Easy"
    elif game_level == 2:
        max_number = 50
        level_name = "Medium"
    elif game_level == 3:
        max_number = 100
        level_name = "Hard"
    else :
        print("Invalid input❗")
        return None , None
    return max_number , level_name

def player_guess():
    guess = 0
    max_attempts = 5
    num_of_attempts = 0
    score = 100
    max_number , level_name = get_difficulty()
    if max_number is None :
        return
    secret_number = random.randint(1,max_number)
    print(f"You selected {level_name} level")
    print(f"Guess the number from 1 to {max_number}")

    while guess != secret_number and max_attempts !=0:
         guess = int(input(f"Enter a number below {max_number}: "))
         if guess < 1 or guess > max_number :
            print(f"Please enter a number from 1 to {max_number}")
            continue
         num_of_attempts +=1
         max_attempts -=1
         score -= 20
         if guess == secret_number :
            print("🎉 Your guess is correct!")
            break
         elif guess > secret_number :
            print(f"Try a number below {guess}")
         else:
            print(f"Try a number above {guess}")
         if max_attempts == 0:
            print(f"😢 Game over! \nYou lost the Game! \nThe number was {secret_number}")
         else:   
            print(f"you have {max_attempts} chances.. ")
    if guess == secret_number:
        print(f"you guess the number in {num_of_attempts} attempts")
        print(f"Your score is {score}")

def computer_guess():
    max_number , level_name = get_difficulty()
    if max_number is None :
        return
    print(f"you select {level_name} level")
    print(f"🤔 So ,Think of a number from 1 to {max_number}")
    input("Press enter when you're ready...")
    low = 1
    high = max_number
    num_of_attempts = 0
    while True:
        if low > high :
            print("⚠️ Oops! Your feedback is inconsistent \nPlease restart the game ")
            break
        guess = (low + high) // 2
        print(f"Computer guessed: {guess}")
        num_of_attempts += 1
        print("1.Too Low")
        print("2.Too High")
        print("3.Correct")
        feedback = int(input("Give a feedback : ")) 
        if feedback == 1:
            low = guess + 1
        elif feedback == 2:
            high = guess - 1
        elif feedback == 3:
            print("🎉 Yahoo!")
            print(f"🤩 Computer guessed the number in {num_of_attempts} attempts")
            break
        else :
            print("Invalid feedback❗")
         
def main_menu():
    while True:
        print("\n======= MAIN MENU ==========")
        print("\n1. Player Guesses")
        print("2. Computer Guesses")
        print("3. Exit")
        choice = int(input("Enter your choice: "))
        if choice == 1:
            print("👤 PLAYER MODE ")
            player_guess()
        elif choice == 2:
            print("💻 COMPUTER MODE")
            computer_guess()
        elif choice == 3:
            print("🤗 Thanks for playing!")
            break
        else:
            print("Invalid choice❗")
            continue
        print("\nPlay Again?")
        print("1.Yes")
        print("2.No")
        play_again = int(input("Enter your choice: "))
        if play_again == 1:
            continue
        else:
            print("🤗 Thanks for playing!")
            break
main_menu()