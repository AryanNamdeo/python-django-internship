# Flexible Calculator using *args
def calculate_total(*numbers):
    return sum(numbers)


# Test cases
print(calculate_total(10, 20, 30))  # Output: 60
print(calculate_total())             # Output: 0
