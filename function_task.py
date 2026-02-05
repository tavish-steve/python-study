#1. square of number
def square_number(num):
     return f"{num} squared is {num * num}"
num= int(input("Enter a number: "))
print(square_number(num))


#2. cube of number
def cube_number(num):
    return f"{num} cubed is {num * num * num}"
number= int(input("Enter a number: "))
print(cube_number(number))

#3. add_numbers(a,b)
def add_numbers(a, b):
     return f"{a} + {b} = {a + b}"
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))
print(add_numbers(num1, num2))


#4.write a python function that checks if a variable password is equal to the string"secret123".if it is print "Access granted" otherwise print "Access denied"
def check_password(password):
    correct_password = "secret123"
    if password == correct_password:
        print("Access granted") 
    else:
        print("Access denied")
user_password = input("Enter password: ")
check_password(user_password)
