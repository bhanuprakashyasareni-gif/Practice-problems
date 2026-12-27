bill = int(input("Enter the units : "))
total = 0
if bill > 0 :
    if bill > 200 :
        a = bill - 200
        total = a * 10
        total += 100 * 7
        total += 100 * 5
    elif bill > 100 :
        a = bill - 100
        total = a * 7
        total += 100 * 5
    elif bill <= 100 :
        total = bill * 5

print(f"Total bill : {total}")
