n=int(input("Enter a number"))
digits=str(n)
power=len(digits)
sum_val=0
for d in digits:
   sum_val +=int(d) **power
if sum_val==n:
   print("Armstrong")
else:
   print("not Armstrong")


for num in range(1,1001):
      Temp=num
      Length=len(str(num))
      Sum_val=0
      while temp > 0:
           rem =temp % 10
           sum_val +=rem **Length
           temp //=10
      if sum_val==num:
               print(num,end=" ")

         