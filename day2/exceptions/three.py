def read_int(path):
    f = None
    try:
        10/0
        f = open(path, "r")
        value = int(f.read().strip())   # may raise ValueError
        res = num/10
        print(num) 
    except FileNotFoundError:
        print("something went wrong")
        print("please check the file path")
    except ValueError:
        print("something wrong with values")
    except NameError:
        print("the data name that you mentioned does not exist")
    except Exception as obje:
        print(f"exception {type(obje)}") 
        print("exception message:", obje) 
    
    print("last line of function")
    return None 

read_int("hello.txt") 
