# Program to calculate n number of powers of a given number

num = int(input("Enter the number: "))
n = int(input("Enter how many powers you want: "))
3
print(f"Powers of {num} are:")

for i in range(1, n + 1):
    power = num ** i
    print(f"{num}^{i} = {power}")
