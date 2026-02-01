# Area of circle calculation
#r = input('Enter radius to calculate area of circle: ')
#area = 3.14159 * float(r) ** 2
#print('Area of circle with radius', r, 'is:', area)

# Swapping two numbers
#a= 4
#print('Before swapping: a =', a, ', b =', b)
#a, b = b, a
#print('After swapping: a =', a, ', b =', b)


# Celsius to Fahrenheit conversion
#c=input('Enter Temperature in Celsius: ')
#f= (float(c) * 9/5) + 32
#print('Temperature in Fahrenheit is:', f)

#list = []
#for i in range(5):
#    num = int(input('Enter Marks of Subject {} : '.format(i+1)))
#    list.append(num)

#print('Marks List:', list)
#total = sum(list)
#average = total / len(list)
#persentage = (total / 500) * 100
#print('Total Marks:', total)
#print(f'persentage: {persentage} %' )


# Convert integer to float and float to integer

#i = int(input('Enter an integer to convert to float: '))
#print('Integer entered:', i, '-> as float:', float(i))

#f = float(input('Enter a float to convert to integer : '))
#print('Float entered:', f, '-> as integer:', int(f))

#list = [3,4,2,1,8]
#print('List:', list)
#sum_list = sum(list)
#print('Sum of list elements:', sum_list)
#max_list = max(list)
#print('Maximum element in the list:', max_list)
#min_list = min(list)
#

#list = []
#for i in range(5):
 #   Name = input(f'Enter Names {i+1} : ')
 #   list.append(Name)
#print('Names List:', list)


list = [4,5,6]
list.append(2)
list.append(3)
print('append 2,3 --> ',list)
list.insert(2,10)
print('insert 10 at loc 2 --> ',list)
list.remove(5)
print('remove 5 --> ',list)
list.pop()
list.pop()
print('pop two element --> ',list)