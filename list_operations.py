# list_operations.py
# Task Level: Beginner - List Manipulations

justice_league = ["Superman", "Batman", "Wonder Woman", "Flash", "Aquaman", "Green Lantern"]
print('Initial list:', justice_league)

# 1. Number of members
print('Number of members:', len(justice_league))

# 2. Add Batgirl and Nightwing
justice_league.extend(["Batgirl", "Nightwing"])
print('After adding Batgirl and Nightwing:', justice_league)

# 3. Move Wonder Woman to the beginning
justice_league.remove("Wonder Woman")
justice_league.insert(0, "Wonder Woman")
print('After moving Wonder Woman to front:', justice_league)

# 4. Separate Aquaman and Flash by inserting Green Lantern between them
# (choose Green Lantern as the separator)
justice_league.remove("Flash")
justice_league.insert(justice_league.index("Aquaman") + 1, "Green Lantern")
justice_league.insert(justice_league.index("Green Lantern") + 1, "Flash")
print('After separating Aquaman and Flash:', justice_league)

# 5. Replace the whole list with new members
justice_league = ["Cyborg", "Shazam", "Hawkgirl", "Martian Manhunter", "Green Arrow"]
print('New Justice League:', justice_league)

# 6. Sort alphabetically and new leader is element at index 0
justice_league.sort()
print('Sorted list:', justice_league)
print('New leader (index 0):', justice_league[0])
