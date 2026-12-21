a=int(input("enter cost price"))
b=int(input("enter selling price"))

if(b>a):
    print("selling price is greater than cost price")
    print("profit amount = ",b-a)
    print("profit percentage = ",(b-a)*100/a)

elif(a>b):
    print("cost price is greater than selling price")
    print("loss amount = ",a-b)
    print("loss percentage = ",(a-b)*100/a)

else:
    print("cost price and selling price is same")