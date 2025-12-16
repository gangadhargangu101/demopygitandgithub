n = int(input("enter the number:"))

for i in range(n):
    print("*")
    for j in range(n):
        if i % 2 == 0:
            print("*")
print(" ")