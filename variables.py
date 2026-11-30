# variables.py
# Task Level: Beginner - Variables

# 1. Create a variable named pi and store the value 22/7 in it. Check its type.
pi = 22 / 7
print('pi =', pi, '| type =', type(pi))

# 2. Create a variable called for and assign it a value 4.
#    This will raise a SyntaxError because "for" is a reserved keyword.
#    Demonstration (commented out to keep script runnable):
# for = 4
# print(for)
# The above is illegal; you must use a different identifier.

# 3. Simple Interest calculation
def simple_interest(principal, rate, time):
    return principal * rate * time / 100

P = 1000  # example principal
R = 5     # example rate (% per year)
T = 3     # years
si = simple_interest(P, R, T)
print('Simple Interest for 3 years =', si)
