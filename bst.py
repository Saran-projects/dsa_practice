from collections import deque
class node:
    def __init__(self,data):
        self.data = data
        self.left = None
        self.right = None
class bst:
    def __init__(self):
        self.root = None
    
    def insertion(self,data):
        self.root = self.insertion1(self.root,data)

    def insertion1(self,root,data):
        if root is None:
            return node(data)
        else:
            if data < root.data:
                root.left = self.insertion1(root.left,data)
            else:
                root.right = self.insertion1(root.right,data)
        return root
    
    
    def inorder(self):
       return self.inorder1(self.root)
    
    def inorder1(self,root):
        if root is not None:
            self.inorder1(root.left)
            print(root.data,end = " ")
            self.inorder1(root.right)
    
    def search(self,data):
        curr = self.root
        while curr is not None:
            if data > curr.data:
                curr = curr.right
            elif data<curr.data:
                curr = curr.left
            else:
                return True
        return False
    
    def height(self):
        return self.height1(self.root)
    
    def height1(self,root):
        if root is None:
            return 0
        left_h = self.height1(root.left)
        right_h = self.height1(root.right)

        return 1+max(left_h,right_h)

    def bfs(self):
        if self.root == None:
            return
        q = deque()
        q.append(self.root)

        while q:
            curr = q.popleft()
            print(curr.data,end = " ")
            if curr.left:
                q.append(curr.left)
            if curr.right:
                q.append(curr.right)
        

            

b = bst()
arr = [5,432,56,3,1,2,34]
for x in arr:
    b.insertion(x)
b.inorder()
print()
print(b.search(5))      
print(b.height()) 
print(b.bfs())



