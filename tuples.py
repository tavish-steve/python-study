#tuples
students = ('Alex', 'Jane', 'Mike', 'Mary', 'John')
print(type(students))
print(students)

#display Jane
print(students[1])
#display Mary
print(students[3])
#display John
print(students[4])
#display Mike
print(students[2])
#display Alex
print(students[0])

# Convert the tuple to a list
student = list(students)

print(student)
# Convert the list back to a tuple
students = (tuple(student))
print(students)

# Add Tavish btwn Alex and Jane
students=list(students)
student.insert(1, 'Tavish')
print(student)
students = (tuple(student))
print(students)

days = ("monday","tuesday","wednesday","thursday", "friday","saturday","sunday")
#1. Find wednesday using an index
print(days[2])
#2. Using a function a find the length of the tuple.
print(len(days))
#3. Replace Thursday with Thur
days=list(days)
days[3]="Thur"
days=tuple(days)
print(days)