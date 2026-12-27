n  = int(input("Enter the number : "))
c = 0

if n > 1 :
    for i in range(2,n):
        if (n%i == 0 ):
             c = 1
             break
    if c != 1 :
        print("its prime number ")
    else:
        print("its not a prime numbe")
else:
    print("Enter the valid number")

