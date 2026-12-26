# Python Program to Removing Punctuation From a String

# define punctuation

punctuations = '''!()-[]{};:'"\,<>./?@#$%^&*_~'''

# To take input form the user 
my_str = input("Enter a string: ")

# remove punctuation from the string
no_punct = ""
for char in my_str:
    if char not in punctuations:
        no_punct = no_punct + char
        
# Display the unpunctuations strng

print(no_punct)