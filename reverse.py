#Palidrome or not
# num=int(input("Enter Number:"))
# rev=0
# ori=num
# while num>0:
       
#         rem=num%10
#         rev=rev*10+rem
#         num=num//10
        
# if ori==rev:
#     print("It is a Palidrome") 
# else:
#     print("Not a Palidrome")           
        

def rev(num):
    rem=num%10
    if num==0:
     return 0
    return rem*10+rev(num//10)
 
    
    
print(rev(1234))
        
   