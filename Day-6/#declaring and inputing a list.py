#declaring and inputing a list

a=[0]*5

for i in range(0,5):
  a[i]=int(input(f"Enter {i+1} value of list : "))

print(a)