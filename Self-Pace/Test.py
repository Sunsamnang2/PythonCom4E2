# # Data Types in Python
# from ast import Add


# int_value = 5
# float_value = 3.14
# string_value = "Hello, World!"
# boolean_value = True
# complex_num = 2 + 3j

# print(type(int_value))
# print(type(float_value))
# print(type(string_value))
# print(type(boolean_value))
# print(type(complex_num))

# #Type Casting
# num_str = "123" 
# num_int = int(num_str)  # Convert string to int
# num_float = float(num_str)  # Convert string to float
# text = str(456)  # Convert int to string

# print(num_int)  # Output: 123
# print(num_float)  # Output: 123.0
# print(text)  # Output: "456"

# #Taking a user input
# user_Name = input("Enter Something: ")
# user_age = input("Enter your age: ")  # Remove leading/trailing whitespace
# print("Hello", user_Name, "you are", user_age, "years old.")

# #New Style
# Name = input("Enter your name: ")
# Age = input("Enter your age: ")
# print(f"Hello {Name}, you are {Age} years old.")  # Using f-string for formatting

# #Operators in Python
# # Arithmetic Operators
# a = 10
# b = 3
# print("Addition:", a + b)  # Output: 13
# print("Subtraction:", a - b)  # Output: 7
# print("Multiplication:", a * b)  # Output: 30
# print("Division:", a / b)  # Output: 3.333...
# print("Floor Division:", a // b)  # Output: 3
# print("Modulus:", a % b)  # Output: 1
# print("Exponentiation:", a ** b)  # Output: 1000

# #Comparison Operators
# x = 5
# y = 10

# print("Equal:", x == y)  # Output: False
# print("Not Equal:", x != y)  # Output: True
# print("Greater than:", x > y)  # Output: False
# print("Less than:", x < y)  # Output: True
# print("Greater than or equal to:", x >= y)  # Output: False
# print("Less than or equal to:", x <= y)  # Output: True
# #logical Operators
# a = True
# b = False

# print(a and b)  # Output: False
# print(a or b)  # Output: True
# print(not a)  # Output: False

# #bitwise Operators
# x = 5  # Binary: 0101
# y = 3  # Binary: 0011

# print("Bitwise AND:", x & y)  # Output: 1 (Binary: 0001)
# print("Bitwise OR:", x | y)  # Output: 7 (Binary: 0111)
# print("Bitwise XOR:", x ^ y)  # Output: 6 (Binary: 0110)
# print("Bitwise NOT:", ~x)  # Output: -6 (Binary: 1010)
# print("Left Shift:", x << 1)  # Output: 10 (Binary: 1010)
# print("Right Shift:", x >> 1)  # Output: 2 (Binary: 0010)

# #Assignment Operators
# x = 5
# print("x =", x)
# x += 3  # Equivalent to x = x + 3
# print("x += 3:", x)
# x -= 2  # Equivalent to x = x - 2
# print("x -= 2:", x)
# x *= 4  # Equivalent to x = x * 4
# print("x *= 4:", x)
# x /= 2  # Equivalent to x = x / 2
# print("x /= 2:", x)
# x //= 2  # Equivalent to x = x // 2
# print("x //= 2:", x)
# x %= 3  # Equivalent to x = x % 3
# print("x %= 3:", x)
# x **= 2  # Equivalent to x = x ** 2
# print("x **= 2:", x)

# #Control Flow Statements
# #Simple if statement
# num = 10
# if num > 0:
#     print("The number is positive.")
# temperature = 30
# if temperature > 25:
#     print("The weather is hot.")

# #if-else statement
# age = 18
# if age >= 18: #Greater than or equal to 18
#     print("You are an adult.")
# else:
#     print("You are not an adult.")

# #if-elif-else statement
# marks = 85
# if marks >= 90:
#     print("Grade: A")
# elif marks >= 80:
#     print("Grade: B")
# else:
#     print("Grade: C")

# #Nested if statement
# score = 85
# if score >= 80:
#     print("Great job!")
#     if score >= 90:
#         print("Excellent!")
#     else:
#         print("Failed exam.")


# #for loop
# fruits = ["apple", "banana", "cherry"]
# for fruit in fruits:
#     print(fruit)

# #other style
# for i in range(5):
#     print(f"number: {i}")

# #while loop
# count = 0
# while count < 5:
#     print("Count:", count)
#     count += 1

# #Loop control statements
# #break statement
# for i in range(10):
#     if i == 5:
#         break
#     print(i)
# #continue statement
# for i in range(10):
#     if i % 2 == 0:
#         continue
#     print(i)
# #pass statement
# for i in range(5):
#     if i == 2:
#         pass  # Do nothing for i == 2
#     else:
#         print(i)
#Loop control statements(Break, Continue, Pass)
# for i in range(10):
#     if i == 5:
#         break  # Exit the loop when i is 5
#     if i == 3:
#         continue  # Skip the rest of the loop when i is 3
#     if i == 7:
#         pass  # Do nothing for i == 7
#     print(f"number: {i}")

# #Functions & Mudules
# #Defining & calling a function
# def greet(name):  
#     return f"Hello, {name}!"
# print(greet("Alice"))

# #other style
# def greet():
#     print("Hello, Welcome to Python!")
# greet()

# #Function Parameters(positional)
# def add(a, b):
#     return a + b
# print(add(5, 3))  # Output: 8

# #Default Parameters
# def greet(name="Guest"):
#     return f"Hello, {name}!"
# print(greet())  # Output: Hello, Guest!
# print(greet("Alice"))  # if you want add name

# #Keyword Parameters
# def introduce(name, age):
#     return f"Hello, {name}! You are {age} years old."
# print(introduce(age=20, name="Samnang"))  # Output: Hello, Samnang! You are 20 years old.

# #*args
# def sum_numbers(*args):
#     return sum(args)
# print(sum_numbers(1, 2, 3, 4, 5))  # Output: 15

# #**kwargs
# def info(**kwargs):
#     for key, value in kwargs.items():
#         print(f"{key}: {value}")
# info(name="Alice", age=30, city="New York")

# #Lambda Functions
# square = lambda x: x ** 2
# print(square(5))  # Output: 25

# #importing Modules(built-in module)
# import math

# print(math.sqrt(16))  # Output: 4.0

# #Data Structures in Python
# #Lists(Dynamic Array)
# fruits = ["apple", "banana", "cherry"]
# print(fruits)  # Output: ['apple', 'banana', 'cherry']  

# #Use Append method to add an element to the list
# fruits = ["apple", "banana", "cherry"]

# fruits.append("orange")
# print(fruits)  # Output: ['apple', 'banana', 'cherry', 'orange']

# fruits [0] = "blueberry"  # Change the first element
# print(fruits)  # Output: ['blueberry', 'banana', 'cherry', 'orange']

# fruits [1] = "kiwi"  # Change the second element
# print(fruits)  # Output: ['blueberry', 'kiwi', 'cherry', 'orange']

# #Tuples(Immutable)
# colors = ("red", "green", "blue")
# print(colors[0])  # Output: red
# print(colors[1])  # Output: green
# print(colors[2])  # Output: blue

#Sets(unique collection)
# numbers = {1, 2, 3, 3, 4, 5}
# numbers.add(6)  # Add an element to the set
# print(numbers)

##Dictionaries(key-value pairs)
# student = {"name": "Samnang", "age": 20, "city": "Phnom Penh"}
# student["age"] = 21  # Update the age
# student["University"] = "Norton University"  # Add a new key-value pair
# print(student)

#String Manipulation
#String Formatting(f-string)
# name = "Samnang"
# age = 20
# print(f"Hello, my name is {name} and I am {age} years old.")

# #(.format())
# name = "Vicheka"
# age = 21
# print("Hello, my name is {} and I am {} years old.".format(name, age))

#String Methods(upper(), lower(), replace(), split())
# text = "Hello Python"
# print(text.upper())
# print(text.lower())
# print(text.replace("Python", "Learner"))
# print(text.split(" "))

#Regular Expression(re module)
import re

text = "phone: 0174366725, email: example@gmail.com"
phone = re.search(r"\d{10}", text)
email = re.search(r"[a-z]+@[a-z]+\.[a-z]+", text)

print(phone.group())
print(email.group())

#File Handling
#Reading & Writing Files(.write())
with open("example.txt", "w", encoding="utf-8") as file:
    file.write("Hello, World.")

#(.read())
with open("example.txt", "r", encoding="utf-8") as file:
    content = file.read()
print(content)

   