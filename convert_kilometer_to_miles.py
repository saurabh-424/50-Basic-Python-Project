kilometers = floats(input("Enter distance in kilometers: "))

#Conversion factor: 1 kilometers = 0.621371

conversion_factor = 0.621371

miles = kilometers * conversion_factor

print(f"{kilometers} kilometers is equal to {miles} miles")