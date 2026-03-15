from collections import deque
q = deque()
q.append(23)
q.append(45)
q.append(12)
print(q.popleft())
print(q.pop())
print(list(q))