# class Node:
#   def __init__(self,data):
#     self.data=data
#     self.prev=None
#     self.next=None
# def printlist(tail): #4000
#   current=tail   #4000
#   while current:  #4000
#     print(current.data,end="->")
#     current=current.prev  #none
#   print(None)

# node1=Node(10)  #1000
# node2=Node(20)  #2000
# node3=Node(30)  #3000
# node4=Node(40)

# node1.next=node2  #2000
# node2.next=node3
# node3.next=node4

# node2.prev=node1
# node3.prev=node2
# node4.prev=node3
# Tail=node4
# printlist(Tail)



class Node:
  def __init__(self,data):
    self.data=data
    self.prev=None
    self.next=None
def printlist(head,tail): #4000

  temp=head
  while temp:
    print(temp.data,end="->")
    temp=temp.next
  print("none")

  current=tail   #4000
  while current:  #4000
    print(current.data,end="->")
    current=current.prev  #none
  print(None)

node1=Node(10)  #1000
node2=Node(20)  #2000
node3=Node(30)  #3000
node4=Node(40)

node1.next=node2  #2000
node2.next=node3
node3.next=node4

node2.prev=node1
node3.prev=node2
node4.prev=node3
Tail=node4
head=node1
printlist(head,Tail)  #1000