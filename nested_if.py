# 1.# Write a program that:
# # = > Takes the user's credit score and annual income as input.
# # =>If the credit score is above 700, check if the income is above 50,000:
# # =>If both conditions are met, print "Loan approved."
# # =>If only the credit score is high, print "Income requirement not met."
# # =>If the credit score is below 700, print "Credit score too low."

credit_score=input("enter credit score:")
income=input("enter annual income:")
credit_score=float(credit_score)
income=float(income)
if credit_score>700:
    if income>50000:
        print("loan approved")
    else:
        print("income requirement not met")    
else:
    print("credit score is below")

# 2.# write a program that takes users age as input
# # if the age is 18 and above ,check if they have  drivers license if they do we print you are eligible to drive
# # if they dont have a drivers license print you are not eligible to drive
# # otherwise you are too young to drive

age = int(input("Enter your age: "))
has_license= input("do you have a lisense:")

if age >= 18:
    if has_license == "yes":
        print("You are eligible to drive")
    else:
        print("You are not eligible to drive")
else:
    print("You are too young to drive")

# #3. Write a Python program that checks if a variable student_score is greater than 90.
#   If true, check if the attendance is greater than 80. If both conditions are true, print "Excellent student", 
#  otherwise print "Good score, but attendance needs improvement"
student_score=90
student_score=input("enter score:")
attendance=input("attendane:")
attendance=int(attendance)
student_score=int(student_score)
if student_score>90:
    if attendance>80:
        print("excellent student")
else:
    print("good score,but attendance need improvement")

#4. write a program that:
# Takes a transaction amount and account type ("Standard" or "Premium") as input.
# If the account type is "Standard":
# Check if the amount is above 500:
# If it is, print "Transaction exceeds the limit for Standard accounts."
# If not, print "Transaction approved."
# If the account type is "Premium":
# Check if the amount is above 1,000:
# If it is, print "Transaction exceeds the limit for Premium accounts."
# # If not, print "Transaction approved."
amount=input("enter amount:")
account=input("enter type of account:")
amount=int(amount)
if account==str("standard"):
    if amount>500:
        print("Transaction exceeds the limit for standard accounts")
    else:
        print("Transaction approved")
elif account==str("premium"):
    if amount>1000:
        print("Transaction exceeds the limit for premium accounts")
    else:
        print("Transaction approved")

#5.asume start_date = '2024-01-01' and end_date = '2024-12-31'. Write a conditional statement that checks:
# If start_date comes before end_date, print "Valid period",
# If start_date is after end_date, print "Invalid period".
# If both dates are the same, print "One-day period".
start_date = '2024-01-01'
end_date = '2024-12-31'
if start_date < end_date:
    print("Valid period")
elif start_date > end_date:
    print("Invalid period")
else:
    print("One-day period")

# 6.Given two strings str1 and str2, write a conditional statement that checks:
# If str1 is longer than str2, print "str1 is longer".
# If str2 is longer than str1, print "str2 is longer".
# If both have equal length, print "Both are of equal length".
str1=input("enter first string:")
str2=input("enter second string:")
if len(str1)>len(str2):
    print("str1 is longer")
elif len(str2)>len(str1):
    print("str2 is longer")

# Given x = 7 and y = 14, write nested conditional statements that print:
# "x and y are both even" if both x and y are even numbers.
# "Only y is even" if only y is even.
# "Neither x nor y are even" if both are odd.

x = 7
y =14
if x % 2 == 0:
    if y % 2 == 0:
        print("x and y are both even")
    else:
        print("Only x is even")
else:
    if y % 2 == 0:
        print("Only y is even")
    else:
        print("Neither x nor y are even")
        
    

        
