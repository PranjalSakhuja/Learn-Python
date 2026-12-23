a=int(input("Enter first element of gp : "))
b=int(input("Enter second element of gp : "))
c=int(input("Enter third element of gp : "))
s=1

if(b/a==c/b):
  r=b/a
  print("First 10 elements of gp are : ")
  for i in range(1,11):
    s=s*r
    print(f"{s}")

else:
  print("Gp is not possible")