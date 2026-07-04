# 0 1 1 2 3 5 8 13  21
# # Most Famous Questions for recursions
# a=0
# b=1
# n=10
# for i in range(n):
#    print(a,end=" ")
#    a,b=b,a+b         #Logic
   
   
   
#  fibonacci series using recursion  
def feb(n):
   if( n==0):
       return 0
   elif(n==1):
       return 1
   
   return feb(n-2)+feb(n-1)
    
print(feb(5))