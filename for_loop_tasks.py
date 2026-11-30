# for_loop_tasks.py
# Task Level: Beginner - For Loop

import random

# 1. Simulate rolling a six‑sided die at least 20 times
rolls = [random.randint(1, 6) for _ in range(20)]
count_6 = rolls.count(6)
count_1 = rolls.count(1)
# Count occurrences of two consecutive sixes
consecutive_6 = sum(1 for i in range(len(rolls) - 1) if rolls[i] == 6 and rolls[i+1] == 6)
print('Rolls:', rolls)
print('Number of 6s:', count_6)
print('Number of 1s:', count_1)
print('Number of "66" sequences:', consecutive_6)

# 2. Jumping‑jacks workout routine (100 total)
TOTAL = 100
completed = 0
while completed < TOTAL:
    # Perform a set of 10 jumping jacks
    completed += 10
    if completed > TOTAL:
        completed = TOTAL
    print(f'You have completed {completed} jumping jacks.')
    # Ask if the user is tired
    answer = input('Are you tired? (yes/no): ').strip().lower()
    if answer in ('yes', 'y'):
        # Ask if they want to skip the rest
        skip = input('Skip the remaining sets? (yes/no): ').strip().lower()
        if skip in ('yes', 'y'):
            print(f'You completed a total of {completed} jumping jacks.')
            break
    else:
        remaining = TOTAL - completed
        if remaining > 0:
            print(f'{remaining} jumping jacks remaining.')
        else:
            print('Congratulations! You completed the workout.')
            break
