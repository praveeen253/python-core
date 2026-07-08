#  decorator is a function that takes another function as input, adds some extra behaviour to it, and 
# returns a new (enhanced) function — WITHOUT changing the original function's code. 

def dec(func):
    def inner(n):
        print("Starting this Function")
        print(func.__name__)     # greet
        func(n)
        print("Ending this Function")
    return inner

@dec
def greet(name):
    print(f"Hello {name}")
print(greet.__name__)          # inner
greet("Nikhil")