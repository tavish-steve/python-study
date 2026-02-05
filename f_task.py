#3.Given a list valid_ids = [101, 102, 103] and a variable user_id = 105, write a conditional statement that:
# Prints "Access Granted" if user_id is in valid_ids.
# Prints "Access Denied" if user_id is not in valid_ids.
valid_ids = [101, 102, 103,]
user_id = 105,
if user_id in valid_ids:
    print("Access Granted")
else:
    print("Access Deneied")

#4.Given a variable value that could be of any type, write a conditional statement that:
# Prints "String Detected" if value is a string.
# Prints "Integer Detected" if value is an integer.
# Prints "Unknown Type" for any other type.

value = 101  # try changing this to 10, 3.5, etc.

if isinstance(value, str):
    print("String Detected")
elif isinstance(value, int):
    print("Integer Detected")
else:
    print("Unknown Type")

#another way by use of type method
value = "Hello"   # try 10 or 3.5

if type(value) == str:
    print("String Detected")
elif type(value) == int:
    print("Integer Detected")
else:
    print("Unknown Type")






