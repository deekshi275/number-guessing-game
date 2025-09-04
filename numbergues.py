import random
number = random.randint(1,100)
attempts = 0
max_attempts = 7

print("gues the number (1 to 100)")

while attempts<max_attempts:
    try:
        guess =int(input(f"atempt {attempts+1}: enter your guess: "))
        attempts +=1
        if guess ==number:
            print("correct your guessed it.")
            break
        elif guess < number:
            print("too low")
        else:
            print("to high")
    
    except ValueError:
        print("plese enter a valid number.")

if attempts == max_attempts and guess != number:

    print(f"out of attempts ! the number was {number}")
