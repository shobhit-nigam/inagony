def percent(x):
    if not(0<=x <=100) :
        raise ValueError(f"percent out of range: {x}")
    return x/100.0 


try:
    result = percent(102)
    print("result:", result)
except ValueError as e:
    print("please input a number between 0 and 100")
    raise 

print("last line")