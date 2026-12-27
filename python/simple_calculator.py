a = int(input("Enter the first number : "))
b = int(input("Enter the second number : "))

operator = input("Enter the operator: ")

if operator == "+" :
    print(f"addition {a + b }")
elif operator == "-" :
    print(f"subtraction {a -b }")
elif operator == "*":
    print(f"multiplication {a * b}")

elif operator == "/" :
    if b != 0 :
        print(f"division {a / b}")
    else:
        print("second number cannot be zero ")
else:
    print("invalid operator.")

