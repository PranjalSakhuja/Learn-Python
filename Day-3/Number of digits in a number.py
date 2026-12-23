x=int(input("Enter a number : "))
count=0

while(x>0):
  x=x//10
  count=count+1

print(f"Number of digits in the number are : {count}")