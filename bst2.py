from collections import deque
class node:
    def __init__(self,value):
        self.value=value
        self.left = None
        self.right = None

class bst:
    def __init__(self):
        self.root = None
    
    def insert(self,value):
       self.root = self.insert1(self.root,value)

    def insert1(self,root,value):
        if root is None:
            return node(value)
        else:
            if value>root.value:
                root.right = self.insert1(root.right,value)
            else:
                root.left = self.insert1(root.left,value)
        return root
    
    def inorder(self):
        return self.inorder1(self.root)
    
    def inorder1(self,root):
        if root is not None:
            self.inorder1(root.left)
            print(root.value,end =" ")
            self.inorder1(root.right)

    def search(self,value):
        if self.root is None:
            print("tree is empty")
            return
        curr = self.root
        while curr is not None:
            if curr.value>value:
                curr = curr.left
            elif curr.value == value:
                return True
            else:
                curr = curr.right
        return False
    
    def height(self):
        return self.height1(self.root)
    
    def height1(self,root):
        if root is None:
            return 0
        left_h = self.height1(root.left)
        right_h = self.height1(root.right)

        return 1+ max(left_h,right_h)
    
    def bfs(self):
        if self.root is None:
            return
        q = deque()
        q.append(self.root)
        while q :
            curr = q.popleft()
            print(curr.value,end=" ")
            if curr.left:
                q.append(curr.left)
            if curr.right:
                q.append(curr.right)

    def pre(self):
        return self.preorder(self.root)

    def preorder(self,root):
        if root is not None:
            print(root.value,end = " ")
            self.preorder(root.left)
            self.preorder(root.right)
            




b = bst()
arr = [5,432,56,3,1,2,34]
for x in arr:
    b.insert(x)
b.inorder()
print()
print(b.search(5))      
print(b.height()) 
print(b.bfs())
b.pre()

    




        



            
              

        
        
