import random

geoMap = [
    [1, 2, 3, 4, 5],
    [6, 7, 8, 9, 10],
    [11, 12, 13, 14, 15],
    [16, 17, 18, 19, 20],
    [21, 22, 23, 24, 25]
]

x = random.randint(0, 4)
y = random.randint(0, 4)
correctPosition = geoMap[x][y]

for i in range(6):
    guess = int(input(f"Attempt {i}: Enter your guess: "))

    if guess == correctPosition:
        print("Correct!")
        break
    else:
        print("Incorrect!")

    if i == 5:
        print("Out of chances! The correct position was", correctPosition)


