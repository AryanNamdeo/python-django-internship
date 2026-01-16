age = int(input("Enter your age: ")) # take input from user.
id_card = input("Do you have an ID card? (yes/no): ").strip().lower() # take input from user and normalize it.


if age >= 18 and id_card == 'yes':
    print("Entry allowed") # if age is 18 or more and user has an ID card so entry is allowed, otherwise entry is denied.
else:
    print("Entry denied")