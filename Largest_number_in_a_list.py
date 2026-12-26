# Python Program to find largest number in a list

numbers = [30, 10, -45, 5, 20]

# Initialize a varible to store the minimum value, initially set to the product

minimum = numbers[0]

# Iterate through the list and update the minimum value if a sammller number

for i in numbers:
    if i > minimum:
        minimum = i
        
# Print the minimum value
print("The largest number in the lsit is: ", minumum)