import heapq
q = []
heapq.heappush(q,21)
heapq.heappush(q,11)
heapq.heappush(q,1)
heapq.heappush(q,21)
heapq.heappush(q,21)
print(heapq.heappop(q))
print(q)