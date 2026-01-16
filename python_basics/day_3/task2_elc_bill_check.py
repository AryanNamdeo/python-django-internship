# Electricity Bill Checker
units = int(input("units consumed: ")) # take input from user.

if units<100:
    print("No charge") #if units are less than 100, user don't need to pay any charge.
elif units>100 and units<300:
    print("Normal Usage.")
else:
    print("Save energy") # "Save energy, or your entire salary will be spent just on paying the bills."
