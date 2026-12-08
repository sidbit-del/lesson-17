try:
    number=int(input("enter a number:"))
    print('number:',number)
except ValueError as ex:
    print("you did not put a number",ex)
