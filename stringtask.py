#Clean up the following variable to give the clean version in lower case.
#name= “  JOHn  .“ to “john”
name= "  JOHn  ."
name=name.strip()
print(name)
name=name.lower()
print(name)
name=name.replace(".","")
print(name)

#Slice the below string to get you the resulting sentence:
#sentence_one = “The Dog Breed is German Shepherd” only display “Breed is German”
sentence_one = "The Dog Breed is German Shepherd"
print(sentence_one)
result=sentence_one[8:24]
print(result)
#sentence_two = “Defeats for the Clinton forces, this was her moment of triumph” only display “Clinton forces”
sentence_two = "Defeats for the Clinton forces, this was her moment of triumph"
print(sentence_two)
result2=sentence_two[15:30]
print(result2)

#Split the below sentence using a semicolon i.e ; And display length of the result. 
#“The lazy dog; ran so fast; it hit the wall.” 

sentence_three = "The lazy dog; ran so fast; it hit the wall."
print(sentence_three)
words=sentence_three.split(";")
print(words)
length=len(words)
print(length)

#first_name="  Joh.n"  last_name="   Do,e" Clean up and display Full name i.e John Doe
first_name="  Joh.n"
last_name="   Do,e"
first_name=first_name.strip()
print(first_name)
last_name=last_name.strip()
print(last_name)
first_name=first_name.replace(".","")
last_name=last_name.replace(",","")
full_name=first_name + " " + last_name
print(full_name)

#Having the string r = '["E","W","C"]' #Manipulate it to display EWC
r = '["E","W","C"]'
print(r)
r=r.replace("[","")
print(r)
r=r.replace("]","")
print(r)
r=r.replace('"',"")
print(r)
r=r.replace(",","")
print(r)


name="tavish alex"
print(name.title())

name="tavish steve"
print(name.capitalize())

name="TAVISH STEVE"
print(name.center(150))
