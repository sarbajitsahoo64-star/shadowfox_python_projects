# numbers.py
# Task Level: Beginner - Numbers

# 1. Format function example
def format_example():
    result = "{} {}".format(145, 'o')
    print('Formatted string:', result)
    # representation is <class 'str'>
    print('Type:', type(result))

format_example()

# 2. Circle area and water volume
import math
radius = 84
pi_val = 3.14
area = pi_val * radius ** 2
print('Circle area =', area)
# Bonus water volume
water_per_sqm = 1.4  # liters per square meter
total_water = int(area * water_per_sqm)  # no decimal
print('Total water in pond (liters) =', total_water)

# 3. Speed calculation
distance = 490  # meters
time_minutes = 7
time_seconds = time_minutes * 60
speed = int(distance / time_seconds)  # integer no decimal
print('Speed (m/s) =', speed)
