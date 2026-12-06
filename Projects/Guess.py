import random

while True:
    secret = random.randint(1,20)
    guess = 0
    tries = 0

    while guess != secret:
        try:
            guess = int(input("Guess a number from 1 to 20: "))
        except ValueError:
            print("Please type a whole number.")
            continue
        
        tries = tries + 1

        if guess < 1 or guess > 20:
            print("Please choose a number from 1 to 20")
        
        if guess < secret:
            print("Too Low")
            
        elif guess > secret:
            print("Too High")
    

    print("You got it in", tries, "tries!")

    again = input("Play again?, (y/n): ")
    if again != "y":
        break
    
