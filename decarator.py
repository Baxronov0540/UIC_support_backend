from ast import Call
from ipaddress import ip_interface
import ssl
from typing import Callable


# def decator(func:Callable):
#        k=0
#        def inner(*args,**kwargs):
#         nonlocal k
 
#         print("starting")
#         func(*args,**kwargs)
#         print("done")
#         k+=1 
#        return inner
# @decator
# def f(A:int):
#     print(A**2)
# f(3)

# f(4)
# def decorator(func:Callable):
#     def wrapper(*args,**kwargs):
#         print(func.__name__)
#         func()
#     return wrapper
# @decorator   
# def salom():
#     print("salom!!!!") 
# salom   
# def decorator(func:Callable):
#     def wrapper(*args,**kwargs):
#         ret=func(*args,**kwargs)
#         print(ret.upper())
#     return wrapper
# @decorator
# def say_hi(s:str):
#     return "Hi "+s
# say_hi("eshmat")
# def decorator(func:Callable):
#     def wrapper(s:str):
#        if s=="": 
#         return "bo'sh string"
#        return func(s)
#     return wrapper
# @decorator
# def string(s:str):
#     return s
# print(string(""))
# print(string("asror"))
# def decorator(func:Callable):
#     def wrapper(s:int):
#         if s<0:
#              print("kirib kelayotgan son manfiy")
#              return       
#         func(s)
#     return wrapper
# @decorator
# def integer(s:int):
#     print(s) 
# integer(-1)       
# def decorat(func:Callable):
#     def wrapper(l:int):
#        if l<0  :     
#         print("dastur manfiy son kiritilsa to'xtaydi")
#         return
#        func(l)
#     return wrapper
# @decorat
# def myfunc(l:int):
#     print((l))
# myfunc(-1)
# myfunc(1)
# from typing import Callable
# def decorator(func:Callable):
#     count=0
#     def wrapper(s):
#      nonlocal count
#      count+=1
#      if count==6:
#       print("dastur tugadi")        
#       return
#      func(s)
#      return wrapper
# @decorator
# def f(s):
#     print(s**2-1)
# f(1)
# f(2)
# f(3)
# f(4)
# f(5)  
#################################################################################################### 
# def decorator(func:Callable):
#     d=dict()
#     k=0
#     def wrapper(*args,**kwargs):
#         nonlocal d
#         nonlocal k
#         s=args[0]
#         if s in d:
#             return d[s]
#         else:
#            if len(d)>2 :
#              d.pop(list(d.keys())[0])
#            res=func(s)
#            d[s]=res  
#         print(d)   
#     return wrapper

# @decorator
# def salom(a):
#     return (a**2) 
# salom(1)
# salom(2)
# salom(3)
# salom(4)
# salom(5)
# salom(6)              
# import random
# import time

# def retry_on_failure(n):
#     """Funksiya xato bersa n marta qayta urinish dekoratori"""
#     def decorator(func):
#         def wrapper(*args, **kwargs):
#             for i in range(1, n + 1):
#                 try:
#                     print(f"🔁 {i}-urinish...")
#                     return func(*args, **kwargs)
#                 except Exception as e:
#                     print(f"❌ Xato: {e}")
#                     if i < n:
#                         print("Qayta urinish...")
#                         time.sleep(0.5)  # biroz kutish (ixtiyoriy)
#                     else:
#                         print(f"⚠️ Funksiya {n} marta urinishdan so‘ng muvaffaqiyatsiz tugadi.")
#         return wrapper
#     return decorator
# @retry_on_failure(5)
# def bolish():
#     a = 10
#     b = random.choice([0, 1, 2])  # ba'zan 0 chiqadi
#     print(f"{a} / {b} = {a / b}")
# bolish()
# bolish()
# bolish()
# bolish()
# bolish()   
# import time
# def decorator(func:Callable):
#     l=[]
#     s=time.time()
#     def wrapper(*args,**kwargs):
#         nonlocal l
#         nonlocal s
#         print("natija kutilmoqda .....")
#         time.sleep(2)
#         res=func(args[0])
#         l.append(res)
#         print(l)
#         if time.time()-s>5:
#             l.clear()
#             s=time.time()    
#     return wrapper
# @decorator
# def salom(s:str):
#     return ("Hi "+s)
# salom("eshamt")
# salom("bexruz")
# salom("arif")
# salom("Asror")
        
# import time
# from typing import Callable

# def time_cache(seconds: int):
#     def decorator(func: Callable):
#         cache = {}  # {arg: (natija, saqlangan_vaqt)}

#         def wrapper(arg):
#             now = time.time()
#             if arg in cache:
#                 result, saved_time = cache[arg]
#                 # agar hali amal qilsa — qaytar
#                 if now - saved_time < seconds:
#                     print(f"Keshdan olindi: {arg}")
#                     return result
#                 else:
#                     print(f"Kesh eskirgan, yangidan hisoblanmoqda: {arg}")
#             else:
#                 print(f"Yangi hisoblanmoqda: {arg}")

#             # yangi hisoblash
#             result = func(arg)
#             cache[arg] = (result, now)
#             return result
#         return wrapper
#     return decorator


# @time_cache(5)
# def salom(s: str):
#     return "Hi " + s


# print(salom("Asror"))
# time.sleep(2)
# print(salom("Asror"))  # keshdan olinadi
# time.sleep(6)
# print(salom("Asror"))  # kesh eskirgan, yangidan hisoblanadi
# print(salom("Bexruz")) # yangi argument → yangi natija
#8
# def decorator (func:Callable):
#     def wrapper(*args,**kwargs):
#         print(type(args[0]))
#     return wrapper
# @decorator
# def f(a):
#     return a
# f(2)
# f("a")
# f(2.3)
# f([123]) 
# #9
# def repeaster(n:int):
#     def decorator (func:Callable):
        
#         def wrapper(*args,**kwargs):
#          for i in range(n):
#             print(func(args[0]))
            
            
#         return wrapper
#     return decorator
# @repeaster(3)
# def f(a):
#         return a
# f(2)
# f("a")
# f(2.3)
#10
# def decorator(func:Callable):
#     def wrapper(*args ,**kwargs):
#         (func(args[0]))
#         return
#     return wrapper 
# @decorator
# def s(a:int):
#     print(a+2)
# s(2)
# s(3)
# s(4)
# s(3)
  