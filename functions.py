# #calculate areaof triangle
def area_of_triangle():
    base = float(input("Enter the base of the triangle: "))
    height = float(input("Enter the height of the triangle: "))
    area = 0.5 * base * height
    print("Area of the triangle is:", area)
area_of_triangle()

# #calculate area of circle
def area_of_circle():
    radius = float(input("Enter the radius of the circle: "))
    area = 3.14159 * radius * radius
    print("Area of the circle is:", area)
area_of_circle()

#making the function reusable
def area_of_circle(radius):
    area = 3.14159 * radius * radius
    print("Area of the circle is:", area)

area_of_circle(10)

#check for password
def check_password(password):
    correct_password = "secure123"
    user_password = input("Enter password: ")
    if user_password == correct_password:
        print("Access granted")
    else:
        print("Access denied")

check_password("user_password")