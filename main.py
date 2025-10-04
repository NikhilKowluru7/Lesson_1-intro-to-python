import random
guess=random.randint(1,100)
while True:
    user_guess=int(input("Enter a guess:"))
    if user_guess>guess:
        print("Your answer is too high!")
    elif user_guess<guess:
        print("Your guess is too low!")
    else:
        print("You guessed it correctly!")
        break