arr=[1,2,3,4,5,6]
k=4

def  reverse(arr,k):
  n=len(arr)
  for i in range(len(arr)//2):
        temp=arr[i]
        arr[i]=arr[n-i-1]
        arr[n-1-1]=temp
        
  for i in range(k//2):
       temp=arr[i]
       arr[i]=arr[k-i]
       arr[k-1]=temp
  
  for i in range(0,(n-k)//2):
       temp=arr[k+i]
       arr[k+i]=arr[k+(n-k)//2-i]
       arr[k+(n-k)//2-1]=temp
  for i in range(n):
       print(arr[i],end=" ")    
reverse(arr,k)       