# def fact(n):
#    fact=1
#    for i in range(1,n+1):
#     fact=fact*i
#    return fact
# n=int(input("Enter Number : "))   
# print(fact(n))   
    
    
    
    
def fact(n):
    
    if n==1 or n==0:
        return 1
    return n*fact(n-1)

print(fact(10))

      
    