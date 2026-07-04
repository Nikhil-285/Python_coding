#Armstrong number
# num=153
# ori=num

# l=len(str(num))
# sum=0
# while num>0:
#     rem=num%10
#     sum=sum+pow(rem,l)
#     num=num//10
# if  sum==ori:
#     print("Armstrong Number")
# else:
#     print("Not an Armstrong Number")       




#factorial
# def fact(n):
#     if n==0 or n==1:
#         return 1
#     return n*fact(n-1)
# print(fact(5))
    
    
#Linear Search
# arr=[44,12,23,55,11]
# key=11
# def linear(arr,key):
    
#  for i in range(len(arr)):
#     if arr[i]==key:
#          return i
#  return -1

# print(linear(arr,key))


#Binar Search

arr=[11,12,13,14,15,16]
key=15
def binary(arr,key):
    beg=0
    end=len(arr)-1
    while beg<=end:
        mid=(beg+end)//2
        if arr[mid]==key:
            return mid
        if arr[mid]>key:
         end=mid-1
        else:
          beg=mid+1  
    return -1      
print(binary(arr,key))        