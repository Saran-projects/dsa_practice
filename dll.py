class node:
    def __init__(self,data):
        self.data = data
        self.prev = None
        self.next = None
    
class dll:
    def __init__(self):
        self.head = None
    
    def inseratb(self,data):
        new_node = node(data)
        if self.head is None:
            self.head = new_node
        self.head.prev = new_node
        new_node.next= self.head
        self.head = new_node
    
    def insertatend(self,data):
        new_node = node(data)
        if self.head is None:
            self.head = new_node
        temp = self.head
        while temp.next is not None:
            temp = temp.next
        new_node.prev = temp
        temp.next = new_node