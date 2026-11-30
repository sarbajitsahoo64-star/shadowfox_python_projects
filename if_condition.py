# if_condition.py
# Task Level: Beginner - If Condition

# 1. BMI Category

def bmi_category():
    try:
        height = float(input('Enter height in meters: '))
        weight = float(input('Enter weight in kilograms: '))
    except ValueError:
        print('Invalid input.')
        return
    bmi = weight / (height ** 2)
    if bmi >= 30:
        category = 'Obesity'
    elif 25 <= bmi < 30:
        category = 'Overweight'
    elif 18.5 <= bmi < 25:
        category = 'Normal'
    else:
        category = 'Underweight'
    print(f'BMI = {bmi:.2f} -> {category}')

# 2. City to Country mapping

def city_to_country():
    countries = {
        'Australia': ['Sydney', 'Melbourne', 'Brisbane', 'Perth'],
        'UAE': ['Dubai', 'Abu Dhabi', 'Sharjah', 'Ajman'],
        'India': ['Mumbai', 'Bangalore', 'Chennai', 'Delhi']
    }
    city = input('Enter a city name: ').strip()
    for country, cities in countries.items():
        if city in cities:
            print(f'{city} is in {country}')
            return
    print('City not found in database.')

# 3. Check if two cities belong to the same country

def same_country_check():
    countries = {
        'Australia': ['Sydney', 'Melbourne', 'Brisbane', 'Perth'],
        'UAE': ['Dubai', 'Abu Dhabi', 'Sharjah', 'Ajman'],
        'India': ['Mumbai', 'Bangalore', 'Chennai', 'Delhi']
    }
    city1 = input('Enter the first city: ').strip()
    city2 = input('Enter the second city: ').strip()
    country1 = country2 = None
    for country, cities in countries.items():
        if city1 in cities:
            country1 = country
        if city2 in cities:
            country2 = country
    if not country1 or not country2:
        print('One or both cities not found.')
    elif country1 == country2:
        print(f'Both cities are in {country1}')
    else:
        print(f"{city1} is in {country1}, {city2} is in {country2}. They don't belong to the same country.")

if __name__ == '__main__':
    print('--- BMI Category ---')
    bmi_category()
    print('\n--- City to Country ---')
    city_to_country()
    print('\n--- Same Country Check ---')
    same_country_check()
