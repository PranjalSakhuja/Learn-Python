#printing list in reverse order

a=[0]*5
b=[0]*5

for i in range(0,5):
  a[i]=int(input("Enter element in list : "))

print("Original list = ",a)

for j in range(0,5):
  b[j]=a[4-j]

print("Reversed list = ",b)