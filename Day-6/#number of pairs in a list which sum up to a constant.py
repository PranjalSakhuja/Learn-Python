#number of pairs in a list which sum up to a constant

constant=10
a=[1,2,3,4,5,6,7,8,9]
count=0

for i in range(0,9):
  for j in range(i+1,9):
    if a[i]+a[j]==10:
      count=count+1
      print(f"Pairs are ({a[i]},{a[j]})")

print(f"Total number of pairs = {count}")