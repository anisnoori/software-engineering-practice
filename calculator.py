def add(a,b):
    return a + b 

    return b + a

def subtract(a, b):
    return a - b
def multiply(a, b):
    return a*b

def divide(a, b):
    if b == 0:
        return "Cannot divide by zero"
    return a / b 
print(add(10,5))
print(subtract(10, 5))
print(multiply(10, 5))
print(divide(10, 2))
print(divide(10, 0))