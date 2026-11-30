# dictionary_tasks.py
# Task Level: Beginner - Dictionary and List of Tuples

# 1. List of friends and tuples with name length
friends = ["Alice", "Bob", "Charlie", "David", "Eve"]
friend_tuples = [(name, len(name)) for name in friends]
print('Friends list:', friends)
print('Friend tuples (name, length):', friend_tuples)

# 2. Expense tracking for you and your partner
your_expenses = {
    "Hotel": 1200,
    "Food": 800,
    "Transportation": 500,
    "Attractions": 300,
    "Miscellaneous": 200
}
partner_expenses = {
    "Hotel": 1000,
    "Food": 900,
    "Transportation": 600,
    "Attractions": 400,
    "Miscellaneous": 150
}

def total(expenses):
    return sum(expenses.values())

your_total = total(your_expenses)
partner_total = total(partner_expenses)
print('\nYour total expenses:', your_total)
print('Partner total expenses:', partner_total)

if your_total > partner_total:
    print('You spent more overall.')
elif your_total < partner_total:
    print('Your partner spent more overall.')
else:
    print('Both spent the same amount.')

# Find category with biggest difference
differences = {cat: abs(your_expenses[cat] - partner_expenses[cat]) for cat in your_expenses}
max_cat = max(differences, key=differences.get)
print('Category with biggest spending difference:', max_cat)
print('Difference amount:', differences[max_cat])
