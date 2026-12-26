# Function to greet a person

def greet(name):
    # Prints a greeting message using the name
    print(f"Hello, {name}!")


# Calling the greet function
greet("Alice")


# Function to add two numbers
def add(a, b):
    # Returns the sum of a and b
    return a + b


# Calling the add function and storing the result
result = add(3, 5)

# Printing the result
print(result)

# Default parameters
def info (name = "Guest"):
    print(f"Hello, {name}")

# Keyword Arguments

def info (name , age):
    print(f"{name} is {age} years old ")
    
# Variable - Length Arguments
def show_args(*args):
    print(args)
    
def show_kwargs(**kwargs):
    print(kwargs)

