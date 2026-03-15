class cqueue:
    def __init__(self,size):
        self.size = size
        self.queue = [None]*size
        self.front = -1
        self.rear = -1
    
    def enque(self,v):
        if (self.rear + 1)% self.size == self.front:
            print("queue is full")
            return
        if self.front == -1:
            self.front = 0

        self.rear = (self.rear + 1)% self.size
        self.queue[self.rear] = v
    
    def dequeue(self):
        if self.front ==-1:
            print("queue is empty")
            return
        value = self.queue[self.front]
        if self.front == self.rear:
            self.front,self.rear =-1
        else:
            self.front = (self.front + 1)%self.size
        
        print(value)

    def display(self):
        if self.front == -1:
            print("queue is empty")
            return
        
        i = self.front
        while True:
            print(self.queue[i],end = " ")
            if i == self.rear:
                break
            i = (i+1)%self.size

q = cqueue(5)
q.enque(3)
q.enque(4)
q.enque(5)
q.enque(6)
q.enque(8)
q.enque(7)
q.display()

        
 