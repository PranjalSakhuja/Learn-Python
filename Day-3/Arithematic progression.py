a=int(input("Enter first element of ap : "))
b=int(input("Enter second element of ap : "))
c=int(input("Enter third element of ap : "))
s=a

if(b-a==c-b):
  x=b-a

  print("First 10 elements of ap are : ")
  for i in range(1,11):
    s=s+x
    print(f"{s}")

else:
  print("Ap is not possible")