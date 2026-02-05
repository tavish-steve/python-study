trainees = ["John", [2, ["James","Mary"]]]
#display 2
print(trainees[1][0])
#display Mary
print(trainees[1][1][1])

#2. Output James  from the list.
print(trainees[1][1][0])

#3. Using a method add 56 at the end of the list.
trainees.append(56)
print(trainees)

#4. Using a method add the name Mike between James and Mary
trainees[1][1].insert(1,"Mike")
print(trainees)

#5. Change the value of 2 to 8
trainees[1][0] = 8
print(trainees)

#6. Remove John and Mary from the list.
trainees.remove("John")
print(trainees)
trainees[0][1].remove("Mary")
print(trainees)
print(trainees[0][1])

 # Removing 56 to restore original structure

#7. Using a function, determine the length of the list
print(len(trainees))
