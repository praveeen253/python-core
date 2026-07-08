# # login by using username and password if invalid credentials print invalid or secure file

# def login(func):
#     def inner():
#         username=input("Enter your Username:")
#         password=input("Enter your Password")
#         if username=="praveen" and password=="Nikki":
#             return func()
#         else:
#             return "Invalid Credentials"
#     return inner
# @login
# def secure_file():
#     return "Secret File"
# print(secure_file())




# def vaild(func):
#     uns = []
#     special_char = ['@',"!","#","$","%","^","&","*"]
#     def inner(us,psd:str):
#         if 8 <= len(psd) <= 15:
#             k = list(filter(lambda x: x in special_char, psd))
#             n = list(filter(lambda x: x.isdigit(), psd))
#             up = list(filter(lambda x:x.isupper(),psd))
#             # print(k)
#             # print(n)
#             # print(up)
#             if up and n and k:
#                 return func(us,psd)
#             else:
#                 return "Invalid Password"
#         else:
#             return "Minimum length of the password is 8 characters"
#     return inner
# @vaild
# def register(username,password):
#     return f"{username}'s Register Successful"
# print(register("praveen","Dhaya143$$"))




# def vaild(func):
#     uns = []
#     special_char = ['@',"!","#","$","%","^","&","*"]
#     def inner(us:str,psd:str,age:int):
#         nonlocal uns
#         if us not in uns:
#             uns.append(us)
#             if 8 <= len(psd) <= 15:
#                 k = list(filter(lambda x: x in special_char, psd))
#                 n = list(filter(lambda x: x.isdigit(), psd))      #n=psd.isalnum()
#                 up = list(filter(lambda x:x.isupper(),psd))
#                 # print(k)
#                 # print(n)
#                 # print(up)

#                 if up and n and k:
#                     if age >=18:
#                         return func(us,psd,age)
#                     else:
#                         return f"Age must be greater than 18"
#                 else:
#                     return "Invalid Password"
#             else:
#                 return "Minimum length of the password is 8 characters"
#         else:
#             return "username already exist"
#     return inner
# @vaild
# def register(username,password,age):
#     return f"{username}'s Register Successful"
# print(register("praveen","Dhaya143$$",17)) 



# import functools

# def ann(func):
#     @functools.wraps(func)
#     def inner(x,y):
#         # print(func._name_)
#         # print(func._annotations_)
#         # print(func._doc__)
#         print(x,y)
#         return func(x,y)
#     return inner


# @ann
# def fun(a:int,b:int)-> int:
#     """Just adding a Doc for the function"""
#     return a+b

# print(fun(10,24))
# print(fun.__name__)
# print(fun.__annotations__)
# print(fun.__doc__)

import functools
import time
def timer2(delay):
    def timer(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            # start = time.asctime()
            start = time.time()
            print("Started: ", start)
            time.sleep(delay)
            print(f"Sum : {func(*args, **kwargs)}")
            end = time.asctime().split()
            end = time.time()
            print(f"End : {end}")
            print("Time taken: ",end-start)
        return wrapper
    return timer
@timer2(10)
def add(x,y):
    """ This is a Doc String"""
    su = 0
    for i in range(1, x + y + 1):
        su += i
    return su

add(100000,200000)
print(add.__doc__)
print(time.asctime())
print(list(time.asctime().split()))