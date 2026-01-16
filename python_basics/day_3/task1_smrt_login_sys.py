# smart login system

# predefined details
og_user = "admin"
og_pass = "python123"

print("Welcome to the Smart Login System.")

# get user input
print("=" * 60)
username = input("Enter your username: ")  
print("=" * 60)
password = input("Enter your password: ")
print("=" * 60)
# check credentials
if username == og_user and password == og_pass:
    print("Login successful.")
if username == og_user:
    pass
elif password != og_pass:
    print("Incorrect password. Please try again.")
else:
    print("User not found.")