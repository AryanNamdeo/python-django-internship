# User Greet System using match-case

def greet_user(name, role="student"):
    match role:
        case "student":
            return f"welcome student, {name}"
        case "admin":
            return f"Welcome Admin, {name}"
        case _:
            return f"Hello, {name}! Your role '{role}' is not recognized."


# Test the function

print(greet_user("Aryan"))
print(greet_user("Python", "admin"))