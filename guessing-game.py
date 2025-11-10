import random
scrt_number = random.randint(1,10)

scrt_number_guess = input("Guess the secret number: ")


while scrt_number_guess != str(scrt_number):
    print()
    print("Wrong! Try again.")
    if int(scrt_number_guess) > scrt_number:
        print()
        print("Too high!")
        print()
    elif int(scrt_number_guess) < scrt_number:
        print()
        print("Too low!")
        print()
    scrt_number_guess = input("Guess again: ")

print("Good job! You did it!")
