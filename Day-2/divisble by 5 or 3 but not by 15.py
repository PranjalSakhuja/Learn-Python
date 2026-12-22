i=int(input("Enter a number"))

if(i%5==0):
  if(i%15==0):
    print(f"{i} is divisble by 5 and 15")

  elif(i%15!=0):
    print(f"{i} is divisble by 5 but not by 15")

elif(i%3==0):
  if(i%15==0):
    print(f"{i} is divisible by 3 and 15")

  elif(i%15!=0):
    print(f"{i} is divisible by 3 but not by 15")

else:
  print(f"{i} is neither divisble by 5 nor by 3")