valid=False
while not valid:
    try:
        number=int(input("enter the number:"))
        while number%2==0:
            print("bye")
            number=int(input("enter another number"))

        valid=True
    except ValueError:
        print("the number you entered is not a number")