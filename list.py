my_list = ['mangoes', 'orange', 'banana', 100, 20, 99.67, True, False]
print(my_list)
print(type(my_list))
print(my_list[5])
print(my_list[4:6+1])
print(my_list[1:4+1])


#create a list of days of the week and display wednesday
my_list2 =['sunday', 'monday', 'tuesday', 'wednesday', 'thursday', 'friday', 'saturday']
print(my_list2)
print(my_list2[3])

list1 = [10, 20, 30, ['alex', 'mike',[100,200,800, ['a','e','i']], 'brian'], 40, 50,['mary',['kevin','david'],'jane'], 60, 70]
print(list1[0])
print(list1[3])
print(list1[3][1])
print(list1[3][2][1])
#diaplay i
print(list1[3][2][3][2])
#dispaly david
print(list1[6][1][1])

#list operations
content = ['mon','tue','wed','thur','fri']
print(content)
content[0]= 'monday'
print(content)
content[1]= 'tuesday'
print(content)
content[2]= 'wednesday'
print(content)
content[3]= 'thursday'
print(content)
content[4]= 'friday'
print(content)

# list methods
# methods are functions inside a class
#append=> used to add an item to the end of the list
content = ['mon','tue','wed','thur','fri']
content.append('sat')
print(content)
content.append('sun')
print(content)

#clear => used to remove all items from the list
# content.clear()
# print(content)

#copy => used to copy a list to another list
new_content = content.copy()
print(new_content)

#count => used to count the number of occurrences of an item in a list
numbers = [10,20,30,10,40,50,10,60,70,10]
count_10 = numbers.count(10)
print(count_10)

#extend => used to add items of one list to another list
list_a = [1,2,3]
list_b = [4,5,6]
list_a.extend(list_b)
print(list_a)

#insert => used to insert an item at a given index
fruits = ['mango','banana','orange']
fruits.insert(1,'grapes')
print(fruits)

#remove => used to remove an item from a list
fruits.remove('banana') 
fruits.remove('orange')
print(fruits)

#pop => used to remove an item at a given index
fruits.pop(1)   
print(fruits)

#reverse => used to reverse the order of items in a list
fruits.reverse()    
print(fruits)

#sort => used to sort the items in a list
numbers = [50,20,10,40,30]
numbers.sort()
print(numbers)

name=['alex','brian','charles','david']
name.sort()
print(name)
#sort in descending order
name.sort(reverse=True)
print(name)

#reverse the sorted list to get back to original order
name.reverse()
print(name)

#find the length of a list
print(len(name))

#nested list
nested_list = [10,20,[30,40,[50,60]],70,80]
print(nested_list[2][2][1])  #output 60
print(nested_list[3])        #output 70
print(nested_list[2][0])     #output 30
print(nested_list[2][2])     #output [50,60]
print(nested_list[2][2][0])  #output 50
#display 40
print(nested_list[2][1])     #output 40
#display 20
print(nested_list[1])        #output 20
#display 10
print(nested_list[0])        #output 10
#display 80
print(nested_list[4])        #output 80
#display 70
print(nested_list[3])        #output 70
#display 30
print(nested_list[2][0])     #output 30
#display 50
print(nested_list[2][2][0])  #output 50
#display 60
print(nested_list[2][2][1])  #output 60

#membership to check if an item exists in a list
colors = ['red', 'blue', 'green', 'yellow']
print('blue' in colors)   #True
print('purple' in colors) #False
