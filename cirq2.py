class queue:
    def __init__(self,n):
        self.size = n
        self.queue = [None]*n
        self.front = -1
        self.rear = -1
    
    def enqueue(self,value):
        if self.front == (self.rear + 1)%self.size:
            print("queue is full")
            return
        if self.front == -1 :
            self.front+=1
        
        self.rear = (self.rear + 1)%self.size
        self.queue[self.rear ] = value 
    
    def deque(self):
        if self.front ==-1:
            print("no elements in queue")
            return
        d = self.queue[self.front]
        self.front = (self.front + 1)%self.size
        return d
    
    def print(self):
        if self.front ==-1:
            print("no elements in queue")
            return
        i = self.front
        while True:
            print(self.queue[i],end = " ")
            if i == self.rear:
                break
            
            i = (i+1)%self.size




        


    
           
       
        
        
            

