import time 
import threading

def taskA():
    seconds = 9
    for remaining in range(seconds, 0, -1):
        print(f"taskA will end in {remaining} seconds")
        time.sleep(1) 

def taskB():
    seconds = 6
    for remaining in range(seconds, 0, -1):
        print(f"taskB will end in {remaining} seconds")
        time.sleep(1) 

def taskC():
    seconds = 3
    for remaining in range(seconds, 0, -1):
        print(f"taskC will end in {remaining} seconds")
        time.sleep(1) 

if __name__ == "__main__":
    print("==Sequential==")
    taskA()
    taskB()
    taskC()