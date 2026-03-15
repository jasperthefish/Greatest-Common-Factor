# Program to find HCF/GCD
print("Enter two numbers")
n1 = int(input("first number: "))
n2 = int(input("second number: "))

# remainder = 1
# if n1 > n2:
#     while remainder!=0:
#         for i in range(1, n2+1, -1):
#             remainder = n1%i
#     print(f"The GCF of {n1} and {n2} is {i}")


# if n1 < n2:
#     while remainder!=0:
#         for i in range(0, n1+1, -1):
#             remainder = n2%i
#     print(f"The GCF of {n1} and {n2} is {i}")


small = min(n1, n2)
for i in range(small, 0, -1):
    if n1%i == 0 and n2%i == 0:
        print("The GCF is", i)
        break