#sum of elements in a list

a=[0]*5

for i in range(5):
  a[i]=(int(input("Enter value in list : ")))

s=0
for j in range(5):
  s=s+a[j]

print(f"Sum of the elements in array = {s}")