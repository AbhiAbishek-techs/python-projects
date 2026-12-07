
import random

top_of_range = input("Type a number: ")

if top_of_range.isdigit():
    top_of_range = int(top_of_range)

    if top_of_range <= 0:
        print("Please type a number larger than 0 next time.")
        quit()
else:
    print("Please type a valid number next time.")
    quit()

random_number = random.randint(1, top_of_range)

guesses = 0

while True:
    user_guess = input("Make a guess: ")

    if user_guess.isdigit():
        user_guess = int(user_guess)
    else:
        print("Please type a valid number next time.")
        continue

    if user_guess < 1 or user_guess > top_of_range:
        print(f"Please guess between 1 and {top_of_range}.")
        continue

    guesses += 1

    if user_guess == random_number:
        print("You got it!")
        break

    elif user_guess > random_number:
        print("You were above the number!")

    else:
        print("You were below the number!")

print("The random number was:", random_number)
print("Number of guesses:", guesses)

 