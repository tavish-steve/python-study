#dictionary = it is a collection which is unordered, changeable and  don't have index.
# In Python dictionaries are written with curly brackets, and they have keys and values.
# used to store multiple data in key:value pairs.
#keys are unique 
#keys must be a string whlie values can be of any data type.

my_dict = {
    "name": "steve tavish",
    "city": "Nairobi",
    "age": 19,
}
print(my_dict)
print(type(my_dict))

#displaying values
print(my_dict["name"])
print(my_dict["age"])
print(my_dict.get("city"))

#adding items to dictionary
my_dict["occupation"] = "software development"
my_dict["contact"] = "0723456789"
print(my_dict)

#update
my_dict["age"] = 20
print(my_dict)

my_dict["city"]="Mombasa"
print(my_dict)


#dictionary methods
 #removing specific items

 #.pop 
my_dict.pop('age')
print(my_dict)

#.popitem remove the last item
my_dict.popitem()
print(my_dict)

# .values => used to display a list of all the values in the dictionary
my_dict.values()
print(my_dict)

# .items =used to display the list of all tuples

#keys()	Returns a list containing the dictionary's keys
my_dict.keys()
print(my_dict)

# fromkeys()	Returns a dictionary with the specified keys and value

#get()	Returns the value of the specified key


