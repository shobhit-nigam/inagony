import time 
import threading

def heavy(name, n=250_000_000):
    s=0
    for i in range(n):
        s = s+i*i
    return s

def worker(name, n, results:dict):
    t0 = time.perf_counter()
    results[name] = heavy(name, n)
    print(f"{name} finishes in {time.perf_counter() - t0:.2f}")

if __name__ == "__main__":
    N = 250_000_000
    print("expected parallel")
    t0 = time.perf_counter()
    rseq = {}
    worker("seq-1", N, rseq)
    worker("seq-2", N, rseq)
    worker("seq-3", N, rseq)
    t1 = time.perf_counter()
    print(f"Sequntial total:{t1 - t0:.2f}s")

    t0 = time.perf_counter()
    rthr = {}
    threads = [
        threading.Thread(target=worker, args = (f"thr-{i+1}", N, rthr))
        for i in range(3)
    ]
    lista = [x*x for x in range(4)]  

    lista = []
    for x in range(4):
        lista.append(x*x)

    for t in threads:
        t.start()
    for t in threads:
        t.join()
    t1 = time.perf_counter()
    print(f"threads total:{t1 - t0:.2f}s")    


    print("main is done")