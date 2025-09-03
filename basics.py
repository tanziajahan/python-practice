#Three ways to calculate sum of odd numbers
#Sum of odd numbers from 1 to 100 in 3 ways

#Method 1:
sum=0
for i in range (1,101):
  if i%2==0:
      continue
  else:
    sum=sum+i
print(sum)

#Method 2:
sum=0
for i in range(1,101):
  if i%2 !=0:
    sum=sum+i
print(sum)

#Method 3:
sum=0
for i in range(1,101,2):
    sum=sum+i
print(sum)
