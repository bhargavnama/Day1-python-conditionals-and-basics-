# Function without arguments and without return statement
def kilometers_to_mile():
    kms = float(input("Enter the number of kilometers: "))
    miles = kms * 0.621371
    print(f"{kms}km are equal to {miles} miles")
    
kilometers_to_mile()


# Function with arguments and without return statement
def days_to_years(days):
    years = days / 365
    print(f"{days} days = {round(years, 2)} years")
    
days = int(input("Ener the number of days: "))
days_to_years(days)


# Function with arguments and with return statement
def greatest(a, b, c):
    return a if(a > b and a > c) else b if(b > a and b > c) else c

a = int(input("Enter the value of a: "))
b = int(input("Enter the value of b: "))
c = int(input("Enter the vaue of c: "))
print(f"Greatest number is: {greatest(a, b, c)}")

# Function without paramenters and with return statement
def fibonacci():
    n = int(input("Enter the value of n: "))
    fib = [0, 1]
    
    for i in range(1, n):
        fib.append(fib[len(fib) - 1] + fib[len(fib) - 2])
        
    return n, fib[len(fib) - 1]

n, num = fibonacci()

print(f"{n}th fibonacci number is {num}")