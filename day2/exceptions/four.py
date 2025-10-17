def read_int(path):
    f = None
    try:
        f = open(path, "r")
        #value = int(f.read().strip())   # may raise ValueError
    except FileNotFoundError:
        print("something went wrong")
        print("please check the file path")
    else: 
        print("in the else block")
    finally:
        print("i run always")
    
    print("last line of function")
    return None 

read_int("hello.txt") 
