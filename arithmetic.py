def add(a, b):
    return a + b

def sub(a, b):
    return a - b

def mul(a, b):
    return a * b

def div(a, b):
    return a / b

def mod(a, b):
    return a % b

def calculate(a, b, operator):
    operation = {
        '+': add,
        '-': sub,
        '*': mul,
        '/': div,
        '%': mod
    }
    
    return operation[operator](a, b)

a = int(input("Enter the value of a: "))
b = int(input("Enter the value of b: "))
operator = input("Enter the operator: ")

result = calculate(a, b, operator)
print(f"Result: {result}")