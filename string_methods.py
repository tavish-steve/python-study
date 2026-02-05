myname="Tavish steve"
print(myname.upper())
myname=myname.lower()
print(myname)
fullname="  Tavish Steve  "
print(fullname.strip())
# replace
fullname="Tavish Steve"
print(fullname.replace("Tavish","Steven"))
#clean text= "  pyThon PROgramming   " to "JAVA PROGRAMMING"
text="  pyThon PROgramming   "
text=text.strip()
print(text)
text=text.lower()
print(text)
text=text.replace("python","JAVA")
print(text)
text=text.replace("programming","PROGRAMMING")
print(text)

# split= used to split a string using a certain character within the string.
sentence="I am a student"
words=sentence.split(" ")
print(words)

#count the number of times a certain character appears in a string
myname="Tavish Steve"
count_s=myname.count("s")
print(count_s)
count_s=myname.count("t")
print(count_s)

#len function= used to count the number of characters in a string including spaces
myname="Tavish Steve"
length=len(myname)
print(length)