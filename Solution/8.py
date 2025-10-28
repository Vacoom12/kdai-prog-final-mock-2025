import random

n = int(input("Enter maximum number: "))
randomNumber = random.randint(0, n)

while True:
    guess = int(input("Enter your guess: "))

    if guess == randomNumber:
        print("Correct!")
        break
    elif guess < randomNumber:
        print("Too low!")
    else:
        print("Too high!")