class node:
    def __init__(self,data):
        self.data = data
        self.next = None
    
class linkedlist:
    def __init__(self):
        self.head = None
    
    def insertbeg(self,value):
        new_node = node(value)
        new_node.next = self.head
        self.head = new_node
    
    def insertend(self,value):
        new_node = node(value)
        if self.head is None:
            self.head = new_node
            return
        
        temp = self.head
        while temp.next:
            temp = temp.next

        temp.next = new_node
    
    def insertatpos(self,data,pos):
        if pos<=0:
            print("enter a valid number")
            return
        d=0
        if pos==1:
            self.insertbeg(data)
            return
        
        new_node = node(data)
        temp = self.head
        while temp.next != None and d != pos-2:
            temp = temp.next
            d+=1

        
        new_node.next = temp.next
        temp.next = new_node

    def display(self):
        temp=self.head
        while temp is not None:
            print(temp.data,end = " ")
            temp = temp.next
        print(None)
    
    def reverse(self):
        prev = None
        curr = self.head

        while curr is not None:
            next_node = curr.next
            curr.next = prev
            prev = curr
            curr = next_node
        self.head = prev




l = linkedlist()
l.insertbeg(12)
l.insertbeg(12)
l.insertbeg(12)
l.insertbeg(12)
l.insertbeg(12)
l.insertbeg(12)
l.insertbeg(12)
l.insertatpos(13,2)
l.display()
l.reverse()
l.display()

        

        
 
    
        
        


    
    