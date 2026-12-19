import random

number = random.randint(1, 100)

while True:
    guess = int(input("Guess number between 1 and 100: "))

    if guess == number:
        print("Correct Guess!")
        break
    elif guess > number:
        print("Too high")
    else:
        print("Too low")
