l=int(input("Enter length of rectangle"))
b=int(input("Enter breadth of rectangle"))

a=l*b
c=2*(l+b)

if(a>c):
  print("Area of rectangle is greater")

elif(c>a):
  print("Circumference of rectangle is greater")

else:
  print("Area is equal to circumference")