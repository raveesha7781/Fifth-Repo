# Dice to roll
import random
count = int(input('How many dice to roll ?? : '))
total = 0
for i in range(count):
    roll = random.randint(1,6)
    total = total + roll
    print ('sum of dice ' , total)

# Enter Numbers
numbers = []
while True :
    number_input = input('Enter a number or quit by pressing enter : ')
    if number_input == "" :
        break
    numbers.append (int(number_input))
numbers.sort (reverse = True)
print ('The five greatest numbers are : ')
for num in numbers[:5]:
    print(num)


# Prime numbers
number = int(input ('Enter a number : '))
if number <= 1 :
    print ('This is not a Prime Number :')
else :
    is_prime = True
    for i in range(2, number):
        if number % i == 0:
            is_prime = False
            break
    if is_prime :
        print ('This is  a Prime Number :')
    else :
        print ('This is not a Prime Number :')

# cities
cities = []
for i in range(5):
    city = input ('Please enter a city name: ')
    cities.append(city)
    print("\nThe cities you entered are : ")
for city in cities:
        print(city)





