# Student Profile Generator using **kwargs

def student_profile(name, **details):
    print(f"Name: {name}")
    
    if details:
        for key, value in details.items():
            print(f"{key.capitalize()}: {value}")
    else:
        print("No additional info")


# Test cases
student_profile("Aryan", age=20, course="Python with django", city="Shahdol")
print()
student_profile("Aryan")