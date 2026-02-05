# print 50 is greater if 10 is less than 50
if 10>50:
    print("50 is greater")
# check if number is even
number = 10

if number % 2 == 0:
    print("The number is even.")
else:
    print("The number is odd.")

#check if number is odd
if number % 2 !=0:
    print("number is odd")
else:
    print("numner is not odd")

password =input("enter password:")
correct_password = "@tavio"

if password ==correct_password:
    print("access granted")
else:
    print("access denied")

#Check if marks is greater than 80 print grade A, if marks is 70 to 80 print grade B,
#  if marks is 60 to 69 print grade C, if marks is 50 to 59 print grade D otherwise print grdae E
marks = int(input("Enter marks: "))

if marks > 80:
    print("Grade A")
elif 70 <= marks <= 80:
    print("Grade B")
elif 60 <= marks <= 69:
    print("Grade C")
elif 50 <= marks <= 59:
    print("Grade D")
else:
    print("Grade E")


# check if age is greater or equal to 18 print adult otherwise minor

age = int(input("Enter your age: "))

if age >= 18:
    print("Adult")
else:
    print("Minor")


