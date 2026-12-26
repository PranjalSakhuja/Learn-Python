#odd indexed elements are doubled and even indexed elements are increased by 10

a=[0]*5

for i in range(5):
  a[i]=int(input("Enter element in list : "))

for j in range(5):
  if(j%2!=0):
    a[j]=2*a[j]
  else:
    a[j]=a[j]+10

print(a)