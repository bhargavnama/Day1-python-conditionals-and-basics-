# Even or Odd
def even_or_odd(num):
    return "odd" if (num & 1) == 1 else "even"

num = int(input("Enter the number: "))
print(f"{num} is an {even_or_odd(num)} number")



# Number is positive or negative
num:int = int(input("Enter a number: "))

if num > 0:
    print(f"{num} is a positive number")

elif num < 0:
    print(f"{num} is a negatie number")
    
else: 
    print(f"{num} is zero")
    
    

# Divisibility check 5 and 11
num: int = int(input("Enter a number: "))

if num % 5 == 0 and num % 11 == 0:
    print(f"{num} is divisible by 5 and 11")
elif num % 5 == 0:
    print(f"{num} is not divisible by 11")
elif num % 11 == 0:
    print(f"{num} is not divisible by 5")
else:
    print(f"{num} is not divisible by 5 and 11")



# Check whether a year is leap year or not
year: int = int(input("Enter a year: "))

if(year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)):
    print(f"{year} is a leap year")

else:
    print(f"{year} is not a leap year")



# Check whether a character is vowel or consonant
vowels = ['a', 'e', 'i', 'o', 'u']
char = input("Enter any character: ")[0]
if char in vowels: print(f"{char} is a vowel")
else: print(f"{char} is a consonant")



# Check whether input is an alphabet
char = input("Enter a character")[0]
if char.isalpha(): print(f"{char} is an alphabet")
else: print(f"{char} is not an alphabet")
    
    
    
# Greatest of three numbers
a: int = int(input("Eter the value of a: "))
b: int = int(input("Enter the value of b: "))
c: int = int(input("Enter the value of c: "))

if a > b:
    if a > c:
        print(f"{a} is greatest")
    else:
        print(f"{c} is greatest")

else:
    if b > c:
        print(f"{b} is greatest")
    else:
        print(f"{c} is greatest")