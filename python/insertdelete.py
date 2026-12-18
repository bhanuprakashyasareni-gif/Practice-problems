#insert and delete operations

def insert():
    
    print("1.insert at starting")
    print("2.insert at ending")
    print("3.insert at the position")

    a = int(input("Enter the option : "))
    if a == 1 :
        fruit = input("Enter the fruit : ")
        fruits.insert(0,fruit)
        print("-"*20)
    elif a == 2 :
        fruit = input("Enter the fruit : ")
        fruits.append(fruit)
        print("-"*20)
    elif a == 3 :
        p = int(input("Enter the position : "))
        f = input("Enter the fruit : ")
        fruits.insert(p,f)
        print("-"*20)
    else:
        print("Enter the valid option")
        print("-"*20)


def delete():
    print("1.delete at starting")
    print("2.delete at ending")
    print("3.delete at the position")

    a = int(input("Enter the option : "))
    if a == 1 :
        if len(fruits) > 0 :
            fruits.pop(0)
            print("-"*20)
        else:
            print("no elements add elements")
            print("-"*20)
    elif a == 2 :
        if len(fruits) > 0 :
            fruits.pop()
            print("-"*20)
        else:
            print("no elements add elements")
            print("-"*20)
    elif a == 3 :
        p = int(input("Enter the position : "))
        if len(fruits) > 0 :
            fruits.pop(p)
            print("-"*20)
        else:
            print("no elements add elements")
            print("-"*20)
    else:
        print("Enter the valid option")
        print("-"*20)
     
        
fruits = []

while True:
    print("+"*30)

    print("1.insert fruit")
    print("2.delete fruit")
    print("3.View fruits")
    print("4.Exit")

    x = int(input("Enter your option : "))

    if x == 1 :
        print("-"*20)
        insert()
    elif x == 2 :
        print("-"*20)
        delete()
    elif x == 3 :
        print(fruits)
        print("-"*20)
    elif x == 4 :
        print("+"*30)
        break
    else:
        print("invalid option")
