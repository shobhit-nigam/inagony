# async_offload_blocking.py
import asyncio
import time

def blocking_cpu_task(n: int) -> int:
    # Deliberately slow loop
    s = 0
    for i in range(n):
        s += i * i
    return s

async def main():
    start = time.perf_counter()
    # Offload CPU function to a worker thread so the event loop stays responsive
    result = await asyncio.to_thread(blocking_cpu_task, 10_000_000)
    elapsed = time.perf_counter() - start
    print("sum of squares:", result, "elapsed:", f"{elapsed:.2f}s")

if __name__ == "__main__":
    asyncio.run(main())
