# Data Types in Python
from ast import Add


int_value = 5
float_value = 3.14
string_value = "Hello, World!"
boolean_value = True
complex_num = 2 + 3j

print(type(int_value))
print(type(float_value))
print(type(string_value))
print(type(boolean_value))
print(type(complex_num))

#Type Casting
num_str = "123" 
num_int = int(num_str)  # Convert string to int
num_float = float(num_str)  # Convert string to float
text = str(456)  # Convert int to string

print(num_int)  # Output: 123
print(num_float)  # Output: 123.0
print(text)  # Output: "456"

# #Taking a user input
# user_Name = input("Enter Something: ")
# user_age = input("Enter your age: ")  # Remove leading/trailing whitespace
# print("Hello", user_Name, "you are", user_age, "years old.")

# #New Style
# Name = input("Enter your name: ")
# Age = input("Enter your age: ")
# print(f"Hello {Name}, you are {Age} years old.")  # Using f-string for formatting

#Operators in Python
# Arithmetic Operators
a = 10
b = 3
print("Addition:", a + b)  # Output: 13
print("Subtraction:", a - b)  # Output: 7
print("Multiplication:", a * b)  # Output: 30
print("Division:", a / b)  # Output: 3.333...
print("Floor Division:", a // b)  # Output: 3
print("Modulus:", a % b)  # Output: 1
print("Exponentiation:", a ** b)  # Output: 1000

#Comparison Operators
x = 5
y = 10

print("Equal:", x == y)  # Output: False
print("Not Equal:", x != y)  # Output: True
print("Greater than:", x > y)  # Output: False
print("Less than:", x < y)  # Output: True
print("Greater than or equal to:", x >= y)  # Output: False
print("Less than or equal to:", x <= y)  # Output: True
#logical Operators
a = True
b = False

print(a and b)  # Output: False
print(a or b)  # Output: True
print(not a)  # Output: False

#bitwise Operators
x = 5  # Binary: 0101
y = 3  # Binary: 0011

print("Bitwise AND:", x & y)  # Output: 1 (Binary: 0001)
print("Bitwise OR:", x | y)  # Output: 7 (Binary: 0111)
print("Bitwise XOR:", x ^ y)  # Output: 6 (Binary: 0110)
print("Bitwise NOT:", ~x)  # Output: -6 (Binary: 1010)
print("Left Shift:", x << 1)  # Output: 10 (Binary: 1010)
print("Right Shift:", x >> 1)  # Output: 2 (Binary: 0010)













