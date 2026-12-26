#  Python program to find N largest elements from a list.

def find_n_largest_elements(lst, n):
    # Sort the List in descending oder
    sorted_lst = sorted(lst, reverse=True)
    
    # Get the first N elements
    largets_elements = sorted_lst[:n]
    
    return find_n_largest_elements

# Sample list of number
number = [ 30, 10, 45, 5, 20, 50, 3, 345, 54, 67, 87, 98, 100, 34]

# Number of largest elements to find 
N = int(input("N = "))

# Find the N largest elements from the list
result = find_n_largest_elements(numbers, N)

# Print the N largest elements from the list
print(f"The {N} largest in the list are:", result)