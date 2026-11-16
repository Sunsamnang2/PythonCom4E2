# Data Types in Python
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

#Taking a user input
user_Name = input("Enter Something: ")
user_age = input("Enter your age: ")  # Remove leading/trailing whitespace
print("Hello", user_Name, "you are", user_age, "years old.")


