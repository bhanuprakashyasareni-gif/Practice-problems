
"""
n = int(input("Enter the number : "))
s = str(n)[::-1]
if n == int(s) :
    print(f"{n} is palindrome number")
else:
    print(f"{s} is not palidrome number")
"""


n = int(input("Enter the number : "))
a = n
z = ''
while n > 0 :
    x = n % 10
    n = n // 10
    z += str(x)
if int(z) == a:
    print(f"{a} is palindrome number ")
else:
    print(f"{a} is not palindrome number ")
