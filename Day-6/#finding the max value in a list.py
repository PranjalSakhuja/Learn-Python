#finding the max value in a list

a=[0]*5

for i in range(5):
  a[i]=int(input("Enter value in list : "))

max=a[0]
for j in range(5):
  if a[j]>max:
    max=a[j]

print(f"Max value in list is {max}")