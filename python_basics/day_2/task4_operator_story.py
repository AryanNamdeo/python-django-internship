# Task 4: Operator Story - A Fun Number Adventure!

print("🎮 Welcome to the Number Adventure Game! 🎮")
print("-" * 50)

# Get two numbers from user
num1 = float(input("Enter your first number: "))
num2 = float(input("Enter your second number: "))

print("\n✨ Let's see what happens with your numbers...\n")

# Arithmetic Operators
print("📊 ARITHMETIC MAGIC:")
print(f"   {num1} + {num2} = {num1 + num2}")
print(f"   {num1} - {num2} = {num1 - num2}")
print(f"   {num1} × {num2} = {num1 * num2}")
print(f"   {num1} ÷ {num2} = {num1 / num2:.2f}")
print(f"   {num1} % {num2} = {num1 % num2:.2f}")
print(f"   {num1} ^ {num2} = {num1 ** num2}")
# Comparison Operators
# Comparison & Logical Decision
print("\n⚖️ THE VERDICT:")

if num1 > num2:
    print(f"🏆 {num1} is the CHAMPION! It's bigger than {num2}")
elif num1 < num2:
    print(f"🏆 {num2} is the CHAMPION! It's bigger than {num1}")
else:
    print(f"🤝 It's a TIE! Both numbers are equal at {num1}")

# Fun bonus message
if (num1 + num2) > 100:
    print("💥 Wow! Their sum is EXPLOSIVE!")
elif (num1 * num2) < 0:
    print("⚡ One positive, one negative - they're OPPOSITES!")
else:
    print("✅ A perfectly balanced pair of numbers!")

print("\n" + "-" * 50)
print("Thanks for playing! 🎉")