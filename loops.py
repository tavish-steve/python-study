fruits = ["Mangoes", "Bananas", "Oranges", "Lemon"]

for i in fruits:
     print(i)

#create a list of numbers from 10 to 50 then iterate to it and print name
numbers = list(range(10, 51))
for num in numbers:
    if num % 2 == 0:
        print(num)

# display odd numbers
numbers = list(range(10, 51))
for num in numbers:
    if num % 2 != 0:
        print(num)

numbers = list(range(10, 51))
odd_numbers = []
for num in numbers:
    if num % 2 == 1:
        odd_numbers.append(num)
print(odd_numbers)

#break is used to stop the loop
for i in range(1, 11):
    if i == 6:
        break
    print(i)

#password validation

correct_password = "secure123"
while True:
    password = input("Enter password: ")
    if password == correct_password:
        print("Access granted")
        break
    else:
        print("Access denied. Try again.")