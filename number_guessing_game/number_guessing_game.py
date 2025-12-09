import random

num = random.randint(1, 100)
while True:
    try:
        guess = int(input("Guess the number:"))
        if (guess > num):
            print("too high!")
        elif (guess < num):
            print("too low!")
        else:
            print("Correct guess! Well done")
            break
    except ValueError:
        print("Please enter a valid number")
