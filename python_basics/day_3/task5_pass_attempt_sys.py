# Password Attempt System
password = "python123"
attempts = 3

while attempts > 0:
    user_input = input("Enter password: ")
    
    if user_input == password:
        print("Access Granted") # if password is correct, access is granted.And the loop is exited.
        break
    else:
        attempts -= 1 # decrement attempts by 1
        if attempts > 0:
            print(f"Incorrect password. {attempts} attempts remaining.") # if password is incorrect and attempts are remaining, user ko infor kiya.
        else:
            print("Account Locked") # 3 attempts khatam hone ke baad account lock kar diya.