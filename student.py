s_no = int(input("Enter the student number: "))
s_name = input("Enter student name: ")
math_score = int(input("Enter the marks scored in maths: ")) 
physics_score = int(input("Enter the marks scored in physics: "))
chemistry_score = int(input("Enter the marks scored in chemistry: "))

total_marks = math_score + physics_score + chemistry_score
average = total_marks / 3

print("-----------------------------------Student Details: -------------------------------")
print(f"Student Number: {s_no}")
print(f"Name: {s_name}")
print(f"Maths: {math_score}")
print(f"Physics: {physics_score}")
print(f"Chemistry: {chemistry_score}")
print(f"Total Marks: {total_marks}")
print(f"Average: {round(average, 2)}")