arr=[11,13,15,17,18]
target=15
def binary(arr,target):
    sp=0
    ep=len(arr)-1
    while(sp<=ep):
        mid=(sp+ep)//2
        if(arr[mid]==target):
            return mid
        if(arr[mid]>target):
            ep=mid-1
        else:
            sp=mid+1    
        
    return -1

print(binary(arr,target))
  