# Demonstrating set behavior with duplicate values
#sets contain only unique elements
numbers ={10,20,30,40,50,10,40,50}
print(numbers)

#set methods

#add() method
numbers.add(60)
print(numbers)

#remove() method
numbers.remove(20)
print(numbers)

#discard() method
numbers.discard(30)
print(numbers)

#clear() method
numbers.clear()
print(numbers)

#re-adding elements to demonstrate pop() method
numbers ={10,20,30,40,50}

#pop() method
popped_element = numbers.pop()
print("Popped element:", popped_element)
print("Set after pop:", numbers)

#length of set
print("Length of set:", len(numbers))

# Check membership
print("Is 40 in the set?", 40 in numbers)
print("Is 100 in the set?", 100 in numbers)

# .set() used to convert data structures to sets

days = {"monday","tuesday","wednesday","thursday", "friday","saturday","sunday","sunday","sunday","sunday"}
print(days)
#Remove friday and sunday from the set using methods.
days.remove("friday")
print(days)

#Add them back to the set
days.add("friday")
print(days)




