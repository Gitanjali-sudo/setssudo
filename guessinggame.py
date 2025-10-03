import random
num = random.randint(0, 10)
counter = 0
answer = False
for i in range(3):
    guess = int(input("Guess the number from 0 - 10."))
    if guess > num:
        print("Too high.")
    elif guess < num:
        print("Too low.")
    else:
        print("You guessed the number!")
        answer = True
        break
if answer == False:
    print("You failed. The number was ", num)