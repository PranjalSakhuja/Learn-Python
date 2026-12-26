#palindrome list

a=[0]*5

for i in range(0,5):
  a[i]=int(input("Enter element in list : "))

flag=bool(False)
for j in range(0,5):
  if a[j]==a[4-j]:
    flag=True
  else:
    flag=False
    break

if flag==True:
  print("List is Palindrome")
else:
  print("List is not palindrome")