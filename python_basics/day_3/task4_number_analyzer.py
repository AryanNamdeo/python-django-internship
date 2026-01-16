num = 20

for i in range(1, num + 1):
    if i % 2 == 0:
        print(f"{i} is Even")
    elif i == 13:
        continue
    else:
        print(f"{i} is Odd")