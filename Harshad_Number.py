# Python Program to determine whether the given number is Harshad number

def is_harshad_number(num):
    # Calculate the sum of the digits of the number
    
    digits_sum = sum(int(i) for i in str(num))
    
    # Check if the number is divisible by the sum of its digits
    
    return num % digit_sum == 0

# Input a number
num = int(input("Enetr a number: "))

# Check if it's a Harshad Number.

if is_harshad_number(num):
    print(f"{num} is a Harshad Number.")
    
else:
    print(f"{num} is not a Harshad Number.")