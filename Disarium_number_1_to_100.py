#  Python program to print all disarium numbers between 1 to 100.

def is_disarium(num):
    num_str = str(num)
    digits_sum = sum(int(i) ** (index + 1) for index, i in enumerate (num))
    
disarium_number = [num for num in range (1, 101) if is_disarium(num)]

print("Disarium number between 1 and 100: ")

for num in disarium_number:
    print(num, end = " | ")