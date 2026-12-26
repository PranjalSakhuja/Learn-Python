#number of elements greater than a specific number

constant=10
a=[0]*5
count=0

for i in range(5):
  a[i]=int(input("Enter element in list"))

for j in range(5):
  if a[j]>constant:
    count=count+1

print(f"Number of elements greater than 10 are {count}")