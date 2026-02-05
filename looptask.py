#1. Write a program that displays a numbers 1 to 50 inside a list.
numbers = list(range(1, 51))
print(numbers)

#2. From 1 above display the ones divisible by 7 or 5 inside a list.
divisible_by_5_or_7 = []
for num in numbers:
    if num % 5 == 0 or num % 7 == 0:
        divisible_by_5_or_7.append(num)
print("divisible_by_5_or_7:", divisible_by_5_or_7)

#3.Find sum and average of values in the range between 10 to 40.
sum_values = sum(range(10, 41))
average_values = sum_values / (41 - 10)
print("Sum of values between 10 and 40:", sum_values)
print("Average of values between 10 and 40:", average_values)

#another loop method on the same task
sum_values = 0
count = 0
for num in range(10, 41):
    sum_values += num
    count += 1
average_values = sum_values / count
print("Sum of values between 10 and 40 (using loop):", sum_values)
print("Average of values between 10 and 40 (using loop):", average_values)

#another method using while loop
sum_values = 0
for i in numbers:
    if 10 <= i <= 40:
        sum_values += i
average_values = sum_values / 31  # There are 31 numbers from 10 to 40 inclusive
print("Sum of values between 10 and 40 (using while loop):", sum_values)
print("Average of values between 10 and 40 (using while loop):", average_values)

#4. Put in a list the first 10 odd numbers between 10 to 50. 
odd_numbers = []
for num in range(11, 50, 2):  # Start from 11 (first odd number after 10), step by 2 to get odd numbers
    if len(odd_numbers) < 10:
        odd_numbers.append(num)
print("First 10 odd numbers between 10 and 50:", odd_numbers)

#another method
numbers = list(range(10, 51))
odd_numbers = []
for num in numbers:
    if num % 2 == 1 and len(odd_numbers) < 10:
        odd_numbers.append(num)
print("First 10 odd numbers between 10 and 50 (another method):", odd_numbers)

#5. write a program that takes a number as input and prints its multiplication table up to 10 using a for loop.
number = int(input("Enter a number: "))
print(f"Multiplication table for {number}:")
for i in range(1, 11):
    print(f"{number} x {i} = {number * i}")
#another method using while loop
number = int(input("Enter a number: "))
numbers=list(range(1, 11))
for i in numbers:
    print(f"{number} x {i} = {number * i}")
    
#6. write a program that counts and prints the number of even numbers between 1 and 50 using a for loop.
even_count = 0
for num in range(1, 51):
    if num % 2 == 0:
        even_count += 1
print("Number of even numbers between 1 and 50:", even_count)

#7.ls1 = [ (“Jay”, ‘20’), (“Mo”, ‘30’), (“Mya”, ‘32’) ]
# Display the total quantity of the 3 above.
ls1 = [("Jay", '20'), ("Mo", '30'), ("Mya", '32')]
total_quantity = 0
for item in ls1:
    total_quantity += int(item[1])
print("Total quantity:", total_quantity)

