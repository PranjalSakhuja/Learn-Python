#difference between sum of even elements and sum of odd elements

a=[0]*5
sum1=sum2=0

for i in range(5):
  a[i]=int(input("Enter element in list : "))

for j in range(5):
  if a[j]%2==0:
    sum1=sum1+a[j]
  else:
    sum2=sum2+a[j]

print(f"Difference of sum of even elements and sum of odd elements = {sum1-sum2}")