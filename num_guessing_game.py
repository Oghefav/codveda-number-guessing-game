from random import randint

def number_guessing_game():
    print("\n\nHey there!. Let\'s play a guessing game.")
    max_attempts = 10
    attempts = 0
    while True:   
        num = randint(1, 100)
        user_guess = input("\nGuess the number I've generated ")
        try:
            user_guess = int(user_guess)
        except ValueError:
            print("Please insert only numbers\n")
            continue

        if user_guess == num:
             print("You guessed the number right")
             break
        elif user_guess > num:
            message = f"Too high, number is {num}" 
        else:
            message = f"Too low, number is {num}"
        
        print(message)
        attempts += 1

        if attempts == max_attempts:
            print("Maximum number of attempts exceeded")
            break

number_guessing_game()
