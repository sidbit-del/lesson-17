try:
    first_number=int(input("enter the first number:"))
    second_number=int(input("enter the second number:"))
    total=first_number/second_number
    print("total:",total)
except ZeroDivisionError:
    print("dividing by zero makes an error you should know that")
except ValueError:
    print("please enter a real number")
except:
    print("wrong input")
else:
    print("no exceptions")
finally:
    print("this will print no matter what")