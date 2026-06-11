import random

answer = random.randint(1,100)
guess = None
num_guess = 0

print('I am thinking of a number between 1 and 100.')
while guess != answer:
    print('Take a guess.')
    guess = int(input('>'))
    if guess > answer:
        print('Your guess is too high.')
    elif guess < answer:
        print('Your guess is too low.')
    num_guess += 1

print('Good job! You got it in ' + str(num_guess) + ' guesses!')

