#  Python Program to Sort Words in Alphabetic Order.

# Program to sort alphabeticaaly the words form a string provides

my_str = input("Enter a string: ")

# breakdown the string into a list of words

words = [word.capitalize() for word in my_str.split()]

# sort the list
words.sort()

# Display the sorted words

print("The sorted words are: ")

for word in words:
    print(word)