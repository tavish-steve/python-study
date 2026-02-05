#take four inputs from the user separately print the largest of the numbers
num1 = input("enter number1:")
num2 =input("enter number2:")
num3 =input("enter number3:")
num4 =input("enter number4:")

num1=int(num1)
num2=int(num2)
num3=int(num3)
num4=int(num4)

if num1>num2 and num1>num3 and num1>num4:
    print("num1 is greater")
elif num2>num3 and num2>num4 and num2>num1:
    print("num2 is greater ")
elif num3>num2 and num3>num4 and num3>num1:
    print("num3 is greater")
else:
    print("num4 is greater")



# 1. Take three inputs from a user, separately. Print the largest of the numbers.
#     Hint: Determine what type of data is taken in as input.
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))

if a >= b and a >= c:
    print("Largest number is:", a)
elif b >= a and b >= c:
    print("Largest number is:", b)
else:
    print("Largest number is:", c)

#2.Take as input from a user the temperature if the temperature is above 30°C display “The temperature is too high”,
# if the temperature is above 15 display “Normal temperature” otherwise display “Cold temperature”


temperature = float(input("Enter the temperature in °C: "))
if temperature>30:
    print("The temperature is too high")
elif temperature>15:
    print("The temperature is normal")
else:
    print("cold temperature")

#3. Write a Python program that checks if a variable x is between 10 and 20 (inclusive)
#and if another variable y is greater than 100. If both conditions are true, print "Conditions met", otherwise print "Conditions not met"
x =int(input("x:"))
y = int(input("y:"))
if x>=10 and  x<=20 and y>100:
    print("condition met")
else:
    print("condition not met")

#4. Write a Python program that checks if a variable password is equal to the string "secret123". If it is, print "Access   granted", otherwise print "Access denied"
password = "secret123"
password =input("password:")
if password =="secret123":
    print("Access granted")
else:
    print("Access denied")

#5. Write a Python program that checks if a variable student_score is greater than 90. If true,
#  check if the attendance is greater than 80. If both conditions are true, print "Excellent student",
#  otherwise print "Good score, but attendance needs improvement"
student_score =int(input("score:"))
attendance =int(input("attendance:"))
if student_score>90:
    print("excellent")
elif attendance>80:
    print("excellent student")
else:
    print("Good score,but attendance needs improvement")
















