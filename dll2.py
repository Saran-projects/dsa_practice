class node:
    def __init__(self,value):
        self.value = value
        self.prev = None
        self.next = None

class dll:
    def __init__(self):
        self.head = None
    
    def insertbeg(self,value):
        new=node(value)
        if self.head is None:
            self.head = new
            return
        self.head.prev = new
        new.next = self.head
        self.head = new
    
    def insertend(self,value):
        new = node(value)
        if self.head is None:
            self.head = new
            return
        temp = self.head
        while temp.next!=None:
            temp = temp.next
        
        new.prev = temp
        temp.next = new
    
    def print(self):
        if self.head ==None:
            print(" linked list empty")
            return
        temp = self.head
        while temp is not None:
            print(temp.value,end = " ")
            temp = temp.next
        print(None)

    def reverseprint(self):
        temp = self.head
        while temp.next is not None:
            temp = temp.next
        while temp is not None:
            print(temp.value,end =" ")
            temp = temp.prev

ll = dll()
ll.insertbeg(4)
ll.insertbeg(5)
ll.insertbeg(6)
ll.insertbeg(7)
ll.insertbeg(8)
ll.insertend(3)
ll.print()
ll.reverseprint()


               

    

    
