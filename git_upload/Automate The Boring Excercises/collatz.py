import sys


def collatz(number):
    if number % 2 == 0:
        number = number // 2
        print(number, end=' ')
    else:
        number = (3 * number) + 1
        print(number, end=' ')
    return(number)

print('Enter an integer:')

try:
    integer = int(input('>'))
except ValueError:
    print('Please enter an integer')
else:
    while integer != 1:
        integer = collatz(integer)


