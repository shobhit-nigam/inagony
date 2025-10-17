
class InvalidIntegerError(Exception):
    """Raised when file content is not a valid integer"""
    pass

def read_int(path):
    f = None
    try:
        f = open(path, r)
        value = int(f.read().strip())   # may raise ValueError
        if not value.isdigit():
            raise InvalidIntegerError(f"Invalid integer in file {value}")
    except :
        print("something went wrong")
    return None


read_int("hello.txt") 

# sample code, won't execute
with open("data.txt") as f:
    print(f.readline()) 

# sample code, wont work
import logging 
    logging.exception("division failed") 