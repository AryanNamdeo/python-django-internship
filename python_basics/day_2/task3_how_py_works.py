# Explaining Python Interpreter and Execution in Simple Terms

print("=" * 60)
print("WHAT IS A PYTHON INTERPRETER?")
print("=" * 60)

print("Python interpreter is like a translator, yah aapke or computer ke beech communication ka meadium hai.")
print("\nYou write: print('Hello')")
print("Interpreter ise translate karta hai:yeinterpretor se kahta  Hey computer, show 'Hello' on screen, screen hello show hone lagta hai.")

print("\n" + "=" * 60)
print("Python code execute kaise hota- STEP BY STEP")
print("=" * 60)

print("\n--- STEP 1: aap python code likhte hai ---")
print("Example: x = 5")
print("         y = 10")
print("         print(x + y)")

print("\n--- STEP 2: Python interpreter ise read karta hai ---")
print("Interpreter: 'Oh, I see yaha code likha hai'")
print("It reads from TOP to BOTTOM, ek time mein ek line read karta hai.")

print("\n--- STEP 3: For each line, interpreter 3 kaam karta hai. ---")
print("  a) PARSE: Code correct hai ya nahi check karta hai or syntax check karta hai")
print("  b) COMPILE: fir usey instructions mein convert karta hai jo computer samajh sake")
print("  c) EXECUTE: un instructions ko run karta hai, or output deta hai")

print("\n--- STEP 4: Real example ---")
x = 5
print(f"Line 1 executed: x = 5 (x is now {x})")

y = 10
print(f"Line 2 executed: y = 10 (y is now {y})")

result = x + y
print(f"Line 3 executed: result = x + y (result is now {result})")

print(result)
print(f"Line 4 executed: print(result) (shown above)")

print("\n--- STEP 5: ye jaruri kyu hai ---")
print("✓ Python ek interpreted language hai jo code ko turant padhta hai or execute karta hai (reads & executes immediately)")
print("✓ Other languages jaise C/C++ compiled hoti hai jisme pehle pura code compile karna padta hai fir run karna padta hai")
print("✓ Isliye python beginners ke liye easy hai or quick feedback milta hai")

print("\n" + "=" * 60)