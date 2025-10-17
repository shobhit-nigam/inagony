from queue import PriorityQueue
pq = PriorityQueue()

pq.put((5, "batman")) 
pq.put((0, "spiderman"))
pq.put((10, "captain America"))

prio, payload = pq.get()

print(payload) 