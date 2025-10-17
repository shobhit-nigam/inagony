import threading, time, random
from queue import Queue

q = Queue(maxsize=0) #unbounded
#q = [] 

def producer(n_items=20):
    for i in range(n_items):
        item = f"item-{i}"
        q.put(item)
        print(f"produced{item}")
        time.sleep(random.random()/10)
    q.put(None)

def consumer():
    while True:
        item = q.get()
        if item is None:
            q.task_done()
            break
        #...... some code to process the item
        print(f"consumed {item}")
        q.task_done()

ta = threading.Thread(target = producer)
tb = threading.Thread(target=consumer, daemon=True)

ta.start()
tb.start()

q.join()
ta.join()
tb.join()


