#Inside 30DaysOfPython create a folder called day_2. Inside this folder create a file named variables.py
#'Day 2: 30 Days of python programming'
#Declare a first name variable and assign a value to it
first_name = "Andiswa"
#Declare a last name variable and assign a value to it
last_name = "Ndzimande"
#Declare a full name variable and assign a value to it
full_name = "Andiswa Ndzimande"
#Declare a country variable and assign a value to it
country = "South Africa"
#Declare a city variable and assign a value to it
city = "Johannesburg"
#Declare an age variable and assign a value to it
age = 28
#Declare a year variable and assign a value to it
year = 2026
#Declare a variable is_married and assign a value to it
is_marrried  = False
#Declare a variable is_true and assign a value to it
is_true = "loved"
#Declare a variable is_light_on and assign a value to it
is_light_on = "Yes "
# Declare a variable skills and assign a value to it 
skills = ['Html ', 'CSS','Python']

#Declare multiple variable on one line
full_name, age, birth_year = "Andiswa Ndzimande", 28, 1900 
# Declare a variable personal_info and assign a value to it 
personal_info = {'full_name' : 'Andiswa Ndzimande',
                 'age' : '28',
                 'country':'South Africa',
                 'skills': 'Software Engineering'}

# Printing the values stored in the variables

# print('First name:', first_name)
# print('First name length:', len(first_name))
# print('Last name: ', last_name)
# print('Last name length: ', len(last_name))
# print('Country: ', country)
# print('City: ', city)
# print('Age: ', age)
# print('Married: ', is_marrried)
# print('Relationship status: ', is_true)
# print('Person information: ', personal_info)
#print('Skills:',  skills)

#Exercise 2
# Check the data type of all your variables using type() built-in function

# print('First name length:', (type(len(first_name))))
# print('Last name: ', (type(last_name)))
# print('Last name length: ', (type(len(last_name))))
# print('Country: ', (type(country)))
# print('City: ', (type(city)))
# print('Age: ', (type(age)))
# print('Married: ', (type(is_marrried)))
# print('Relationship status: ',(type(is_true)))
# print('Person information: ', (type(personal_info)))
# print('Skills:',  (type(skills)))

# Using the len() built-in function, find the length of your first name
#print('First name length:',(len(first_name)))

# Compare the length of your first name and your last name
#print('First name length vs Last name Length',(len(first_name) ,(len(last_name))))

# Declare 5 as num_one and 4 as num_two
num_one = 5
num_two = 2

# Add num_one and num_two and assign the value to a variable total
total = num_one + num_two
print(total)
# Subtract num_two from num_one and assign the value to a variable diff
diff = num_one - num_two
print(diff)
# Multiply num_two and num_one and assign the value to a variable product
product = num_one * num_two
print(product)
# Divide num_one by num_two and assign the value to a variable division
division = num_one / num_two
print(division)
# Use modulus division to find num_two divided by num_one and assign the value to a variable remainder
remainder = num_one % num_two
print(remainder)
# Calculate num_one to the power of num_two and assign the value to a variable exp
Exp = num_one**num_two
print(Exp)
# Find floor division of num_one by num_two and assign the value to a variable floor_division
floor_division = num_one // num_two
print(floor_division)
# The radius of a circle is 30 meters.
circle_radius = '30 meters'
# Calculate the area of a circle and assign the value to a variable name of area_of_circle
import math
area_of_circle = math.pi *(30 **2)
print(area_of_circle)
# Calculate the circumference of a circle and assign the value to a variable name of circum_of_circle
circum_of_circle = 2* math.pi *30
print(circum_of_circle)
# Take radius as user input and calculate the area.
radius = float(input('What is the radius of the circle?: '))
area_of_circle = math.pi *(radius **2)
print(area_of_circle)

# Use the built-in input function to get first name, last name, country and age from a user and store the value to their corresponding variable names
first_name = input('What is your name: ')
last_name = input('What is your last: ')
country = input('Which country do you come from: ')
age = input( 'How are old are you: ')
# Run help('keywords') in Python shell or in your file to check for the Python reserved words or keywords