a=float(input("enter your price"))
b=float(input("enter selling price"))
if b>a:
    c=b-a
    print("total profit is {0}".format(c))
else:
    print("no profit")