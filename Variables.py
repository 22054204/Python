# Variables = A container for a value (String, integer, float, boolean)
#             A variable behaves as if it was the value it contains.

# single and double quotes both will work to print

# Strings
first_name = "John"
food = "Food"
email = "xyz123@gmail.com"

print(first_name)
print("Hello " + first_name)
print(f"Hello {first_name}")   # f -> means format.
print(f"You like {food}")
print(f"Your email is {email}")

# Integers
age = 21
quantity = 3
num_of_students = 80

print(f"You are {age} years old.")
print(f"You are buying {quantity} items")
print(f"Your class has {num_of_students} students")

# Float
price = 10.99
gpa = 8.45
distance = 15.7

print(f"The price is ${price}")
print(f"Your GPA is {gpa}")
print(f"You ran {distance} km")

# Boolean
is_student = True
is_online = False
for_sale = True

print(f"Are you a student? {is_student}")
print(f"Are you online? {is_online}")
print(f"Is the item for sale? {for_sale}")

message = "Welcome Student!" if is_student else "Welcome Guest!"
print(message)

# Checking data types
print(type(first_name))
print(type(age))
print(type(price))
print(type(is_student))