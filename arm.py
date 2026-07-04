num=153
ori=num

l=len(str(num))
sum=0
while num>0:
    rem=num%10
    sum=sum+pow(rem,l)
    num//=10

if(sum==ori):
    print("num is armstrong")   
else:
    print("num is not armstrong")    