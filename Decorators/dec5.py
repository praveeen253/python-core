# def my_decorator(fun):
#     def inner(n):
#         fun(n)
#         print(fun.__name__)
#     return inner
# # @my_decorator
# def say_hello(name):
#     print(f"hello {name}")
# say_hello=my_decorator(say_hello)
# print(say_hello.__name__)
# say_hello("praveen")

# Write a decorator called validate_positive that checks all positional arguments passed 
# to a function. If any argument is negative, print an error message and return None without 
# calling the function. Test it on a function multiply(a, b). 

# def multiply(fun2):
#     def inner(*args,**kwargs):
#         for arg in args:

#     return inner

# @multiply
# def fun1(a,b):
#     print(a*b)
# print(fun1.__name__)
# fun1(5,3)


