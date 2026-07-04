#iterative Method
# num=1738
# sum=0
# while(num!=0):
#     sum=sum+(num%10)
#     num//=10

# print(sum)    

#Recursive Method
def summ(n):
    if(n==0):
        return 0
    
    else:
        sum=(n%10)+summ(n//10)
        return sum
print(summ(1234))    