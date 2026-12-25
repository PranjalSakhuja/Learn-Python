#pattern 18

n=int(input("Enter a number : "))

for i in range(1,n+1):
  for j in range(1,i+1):
    if(i%2!=0):
      print(f"{j}",end=" ")
    else:
      print(chr(j+64),end=" ")
  print()