class node:
    def __init__(self,value):
        self.value = value
        self.next = None

class ll:
    def __init__(self):
        self.head = None
    
    def insertatbeg(self,value):
        if self.head == None:
            self.head = node(value)
        curr = node(value)
        curr.next = self.head
        self.head = curr

    def insertatend(self,value):
        if self.head == None:
            self.head = node(value)
        temp = self.head
        while temp.next!=None:
            temp = temp.next
        new = node(value)
        temp.next = new

    def insertatpos(self,value,pos):
        if pos<=0:
            print("invalid position")
            return
        d =0 
        if pos ==1:
            self.insertatbeg(value)
        temp = self.head
        while temp.next is not None or d!=pos-2:
            temp = temp.next
            d+=1

        new = node(value)
        new.next = temp.next
        temp.next = new

    def dis(self):
        temp = self.head 
        while temp is not None:
            print(temp.value,end = " ")
            temp = temp.next

    def reverse(self):
        prev = None
        curr = self.head
        if curr is not None:
            nxt = curr.next
            curr.next = prev
            prev = curr
            curr = nxt
        self.head = curr

      



    

        