def read_int(path):
    f = None
    try:
        f = open(path, r)
        value = int(f.read().strip())   # may raise ValueError
    except :
        print("something went wrong")
    return None


read_int("hello.txt") 
