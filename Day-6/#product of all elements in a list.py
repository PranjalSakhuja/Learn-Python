#product of all elements in a list

a=[0]*5

for i in range(5):
  a[i]=int(input("Enter value in list : "))

s=1
for j in range(5):
  s=s*a[j]

print(f"Product of all elements in list = {s}")