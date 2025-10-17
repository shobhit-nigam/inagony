# async_intro
import asyncio
import time

async def fetch(name, delay):
    # Pretend this is a network call
    print(f"[{name}] start")
    #time.sleep(delay)
    await asyncio.sleep(delay)  # yields control to the event loop
    print(f"[{name}] done after {delay}s")
    return name, delay

async def main():
    start = time.perf_counter()
    # Kick off 3 tasks concurrently
    tasks = [asyncio.create_task(fetch(f"job{i}", i)) for i in (1, 2, 3)]
    results = await asyncio.gather(*tasks)  # wait for all
    elapsed = time.perf_counter() - start
    print("results:", results)
    print(f"elapsed: {elapsed:.2f}s (should be ~3s, not 1+2+3=6s)")

if __name__ == "__main__":
    asyncio.run(main())
