import random
number_of_streaks = 0

all_h = ['H', 'H', 'H', 'H', 'H', 'H']
all_t = ['T', 'T', 'T', 'T', 'T', 'T']

for experiment_number in range(100):
    experiment = []
    for flip in range(100):
        result = random.randint(0,1)
        if result == 0:
            experiment.append('H')
        else:
            experiment.append('T')

    # test for 6 H/T
    streak_found = False
    for i in range(95):
        if experiment[i:i+6] == all_t or experiment[i:i+6] == all_h:
           streak_found = True
           break
    if streak_found:
        number_of_streaks += 1

print(number_of_streaks)
print('Done')
