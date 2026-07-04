# name="Ritesh"
# name=name[::-1]    #slicing method
# print(name)

#Second Method
# s="madan"
# res=""
# for i in range(len(s)-1,-1,-1):
#     res+=s[i]
# print(res)    



#Recursion Method
def rev(s):
    if s=="":
        return s
    return s[-1]+rev(s[:-1])
s="nikhil"
print(rev(s))
    