# Taking input
radius = int(input("Enter the radius of the base of cylinder: "))
height = int(input("Enter th height of the cylinder: "))

# Processing Volume
PI = 3.14
volume = PI * radius ** 2 * height

# Printing the output
print(f"Volume of the cylinder is {volume:.2f}")