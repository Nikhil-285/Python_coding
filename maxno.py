# arr=[23,3,65,13,35,54,1]
# def max(arr):
#     maxx=-1
#     for i in range(len(arr)):
#         if arr[i]>maxx:
#             maxx=arr[i]
#     return maxx  
# print(max(arr))      

arr=[23,3,65,13,35,54,1]
def min(arr):
    minn=100
    yes=False
    for i in range(len(arr)):
        if arr[i]<minn:
            minn=arr[i]
            yes=True
    if(yes):
        return minn
    else:
        return -1
print(min(arr))        
    
