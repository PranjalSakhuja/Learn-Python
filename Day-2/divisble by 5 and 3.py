i=int(input("Enter a number"))

if(i%5==0 and i%3==0):
  print(f"{i} is divisible by both 5 and 3")

elif(i%5==0 and i%3!=0):
  print(f"{i} is divisible by 5 but not by 3")

elif(i%3==0 and i%5!=0):
  print(f"{i} is divisible by 3 but not by 5")

else:
  print(f"{i} is not divisble by 5 and 3")