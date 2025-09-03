c_no = int(input("Enter the customer number: "))
c_name = input("Enter the customer name: ")
pmr = int(input("Enter present month reading: "))
lmr = int(input("Enter last month reading: "))

cpu = 3.80
total_units = pmr - lmr
c_bill = cpu * total_units

print("-----------------------------------Customer Details------------------------------")
print(f"Number: {c_no}")
print(f"Name: {c_name}")
print(f"Last Month Reading: {lmr}")
print(f"Current Month Reading: {pmr}")
print(f"Total Units used: {total_units}")
print(f"Cost per unit: {cpu}")
print(f"Current Bill: {round(c_bill, 2)}")