# This program finds the largest of three numbers entered by the user.
#a= int(input('Enter a number: '))
#b= int(input('Enter another number: '))
#c= int(input('Enter one more number: '))
#if a >= b and a >= c:
#    print(f'{a} is the largest number')
#elif b >= a and b >= c:
#    print(f'{b} is the largest number')
#else:
#    print(f'{c} is the largest number')


# This program checks if a number entered by the user is positive, negative, or zero.
#number = int(input('Enter a number: '))
#if number == 0:
#    print('The number is zero')
#elif number > 0:
#    print('The number is positive')
#else:
#    print('The number is negative')


# This program calculates the total price after applying a discount based on the total amount entered by the user.
#total = float(input('Enter Total Amount: '))
#if total < 0:
#    print('Invalid Input')
#    exit()
#elif total == 0:
#    print('Total Amount is Zero')
#    exit()
#elif total >= 500:
#    discount = total * 0.2
#    total = total - discount
#    print(f'total price = {total} 20% ' )
#elif total >= 200:
#    discount = total * 0.1
#    total = total - discount
#    print(f'total price = {total} 10% ' )
#else:
#    print(f'total price = {total} no discount' )


# This program checks if the entered username and password match the predefined credentials.
#name = input('Enter name : ')
#password = input('Enter password : ')
#if name == 'admin' and password == '1234':
#    print('Welcome Admin')
#else:
#    print('incorrect pass or name')


# This program evaluates the strength of a password based on its length.
#password = input('Enter password : ')
#if len(password) < 6:
#    print('weak password')
#elif len(password) <= 10:
#    print('medium password')
#else:
#    print('strong password')


# This program checks the speed of a vehicle and provides feedback based on the speed entered by the user.
##speed = int(input('Enter speed : '))
#if speed < 0:
#    print('Invalid speed')
#elif speed <= 60:
#    print('You are driving within the speed limit')
#elif speed <= 80:
#    print('You are driving a bit fast, slow down')
#else:
#    print('You are driving too fast, you will be fined')

# This program classifies the weather based on temperature, humidity, and wind speed entered by the user.
#temperature = float(input('Enter temperature in Celsius: '))
#humidity = float(input('Enter humidity percentage: '))
#wind_speed = float(input('Enter wind speed in km/h: '))
#if (20 <= temperature <= 30) and (30 <= humidity <= 60) and (0 <= wind_speed <= 10):
#    print("Weather is Pleasant")
#elif (15 <= temperature <= 35) and (20 <= humidity <= 80) and (0 <= wind_speed <= 25):
#    print("Weather is Normal")
#else:
#    print("Weather is Harsh")



# This program prints all even numbers from 1 to 50.
#for i in range(50):
#    if i%2 == 0:
#        print(i)


# This program prints the squares of numbers from 1 to 10.
#print("Squares of numbers from 1 to 10:")
#for i in range(1, 11):
#    print(i*i)


# This program counts the number of vowels in a given string entered by the user.
#string = input('Enter a string: ')
#vovels = 0
#for char in string:
#    if char in 'aeiouAEIOU':
#        vovels += 1
#print(f'Number of vowels in the string: {vovels}')

# This program prints marks greater than 50 from a predefined list.
#marks= [85, 50, 78, 10, 30, 90, 45, 60]
#for mark in marks:
#    if mark > 50:
#        print(f'Mark: {mark} ')

# This program prints the multiplication table of a number entered by the user.
#table_num = int(input('Enter a number to print its multiplication table: '))
#print(f'Multiplication table of {table_num}:')
#for i in range(1, 11):
#    print(f'{table_num} x {i} = {table_num * i}')

# This program prints all odd numbers from 1 to 10 using a while loop.
#i= 1
#while i <= 10:
#    if i % 2 != 0:
#        print(i)
#    i += 1


# This program continuously prompts the user to enter a password until the correct one is provided.
#passs = 'secret'
#while True:
#    password = input('Enter password : ')
#    if password == passs:
#        print('Access Granted')
#        break
#    else:
#        print('Incorrect Password, try again.')


# This program repeatedly asks the user to enter a number and prints its square until the user types 'exit'.
#while True:
#    input_str = input('Enter a number (or type "exit" to quit): ')
#    if input_str.lower() == 'exit':
#        print('Exiting the program.')
#        break
    