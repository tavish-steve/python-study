#Convert a float to an integer with an inbuilt function in Python
#temp = 56.8926 to 57
temp = 56.8926
print(int(round(temp)))

#Convert the float below to give the results as follows
# temp = 56.8926 to 56.89 
temp2 = 56.8926
print(round(temp2,2))

#Convert the float below to give the results as follows
# temp = 56.8926 to 56.893 
temp3 = 56.8926
print(round(temp3,3))

#Convert the float below to give the results as follows
# temp=56.8926 to 8.926 
temp4 = 56.8926
#convert to string
temp4 = str(temp4)
print(temp4)
#slicing
temp4= temp4[3:7]
print(temp4)
#concatination
temp4 = temp4[0]+"."+ temp4[1:4]
print(temp4)
#convert back to float
temp4 = float(temp4)
print(temp4)

#convert to 5.6
temp5=  56.8926
#convert to string
temp5= str(temp5)
print(temp5)
#slicing
temp5= temp5[0:2]
print(temp5)
#concatination
temp5= temp5[0] + "." + temp5[1]
print(temp5)
#convert back to float
temp5= float(temp5)
print(temp5)

students ='alex','tavio', 'brian'
print(students)
print(type(students))