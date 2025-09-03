principle = int(input("Enter the principal amount: "))
rate = float(input("Enter the rate of intrest: "))
months = int(input("Enter the total number of months: "))

si = (principle * rate * months) / 100
amount = principle + si

print(f"Intrest is {si}")
print(f"Total amount is {amount}")