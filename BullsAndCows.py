import random
import time

user_digits = set()

def number_generator():
    number = ""
    digits = random.sample("0123456789", 4)
    for digit in digits:
        number += digit
    return number

def user_input(attempt):
    user_digits.clear()
    print(f"Attempt {attempt}")
    user_guess = input("Guess a four digit number: ").strip()
    for user_digit in user_guess:
        user_digits.add(user_digit)
    return user_guess

def bulls_counter():
    bulls = 0
    for i in range(4):
        if user_guess[i] == number[i]:
            bulls += 1
    return bulls

def cows_counter():
    cows = 0
    for j in range(4):
        if number[j] in user_digits:
            cows += 1
    cows -= bulls_counter()
    return cows

def rules():
    time.sleep(0.5)
    print("Rules:")
    time.sleep(1)
    print("1. The number must contain four unique digits. No digit may be repeated.")
    time.sleep(2.5)
    print("2. The number must contain exactly 4 digits. No more, no less.")
    time.sleep(2.5)
    print("3. The number cannot begin with 0.")
    time.sleep(2.5)
    print("4. The number must not contain other characters (duh).")
    time.sleep(2.5)
    print()
    print()


rules()
number = number_generator()
while(number[0] == "0"):
    number = number_generator()

user_guess = user_input(1)
i = 2
while user_guess != number:
    while len(user_guess) != 4 or user_guess.isdigit() != True or (user_guess[0] == "0" or len(user_digits) != 4):
        print()
        user_guess = user_input(i)
        continue

    print(f"Bulls: {bulls_counter()}")
    print(f"Cows: {cows_counter()}")

    user_guess = user_input(i)
    i += 1

print()
print()
print("You guessed the number correctly!")
print(f"You took {i-1} attempt(s)")