arr=[11,42,14,5,36,77]
target=5
def linear(arr,target):
    for i in range(len(arr)):
        if arr[i]==target:
            return i
    return -1
    
print(linear(arr,target))    
    
     