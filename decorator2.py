# from typing import Callable


# def decarotor(func:Callable):
#     def wrapper():
#         print("Starting ....")
#         func()
#         print("Done!!")
#     return wrapper
# @decarotor
# def hi():
#     print("Hi salom!")    
# hi()
#2
# from typing import Callable
# def decarotor(func:Callable):
#     n=0
#     def wrapper():
#         nonlocal n
#         func()
#         n+=1
#         print(n)
#     print(n)
#     return wrapper
# @decarotor
# def hi():
#     print("Hi salom!")    
# hi()
# hi()
# hi()
# hi()
#3
from curses.ascii import FF
from types import WrapperDescriptorType
from typing import Callable

from rich import print_json
# from typing import Callable


# def decorator(func:Callable):
#     def wrapper():
#         func().__name__
#     return wrapper
# @decorator
# def hi():
#     print("hello world")    
#4
# from typing import Callable


# def decorator(func:Callable):
#     def wrapper(s):
#         res=func(s)
#         return  res.upper()
#     return wrapper
# @decorator
# def hi(s):
#     return (f"hello {s}")
# print(hi("asror")) 
#7
# def decorator(func:Callable):
#     def wrapper(*args,**kwargs):
#         print("Bajarilmoqda ....")
#         for i in args:
#             print(i)
#     return wrapper
# @decorator
# def hi(s)   :
#     print(s)
# hi(1,2,3,3,4,5,)         
#8
# def decorator(func:Callable):
#     def wrapper(*args,**kwargs):
#         for i in args:
#             print(type(i))
#         return func(*args,**kwargs)    
#     return wrapper        
# @decorator
# def f(*s):
#     return s
# print(f(1,2,2.3,"we",True))
#9
# def sanash(n:int):
#  def decorator(func:Callable):
#     def wrapper(*args,**kwargs):
#         for i in range(n):
#             print(func(*args,**kwargs))
#     return wrapper
#  return decorator
# @sanash(3)
# def f(a):
#     return a+2 
# f(2)       
# #10
# def decorator(func:Callable):
#     def wrapper(*args,**kwargs):
#         if func(*args,**kwargs) is None:
#             return "No result"
#         return func(*args,**kwargs)
#     return wrapper
# @decorator
# def f():
#     return None
# print(f())
#11
# def decorator(func:Callable):
#     def wrapper(*args,**kwargs):
#         k=[]
#         for i in args:
#             if i%2==0:
#                 k.append(i)
#         return func(*tuple(k))
#     return wrapper
# @decorator
# def f(*n):
#     return n
# print(f(2,4,6,8))
# def decorator(func:Callable):
#     n=0
#     def wrapper(*args,**kwargs):
#      l=[]
#      nonlocal n
#      for i in args:
#          if isinstance(i,str):
#           l.append(i.lower())
#          else:
#              l.append(i) 
#      n+=1
#      if n>5:
#          return "5 tadan oshib ketdi"        
#      return func(*tuple(l))     
               
#     return wrapper
# @decorator
# def f(*n):
#     return n
# print(f("ASsror","GIU",4))
# print(f("ASsror","GIU",4))
# print(f("ASsror","GIU",4))
# print(f("ASsror","GIU",4))
# print(f("ASsror","GIU",4))
# print(f("ASsror","GIU",4))
#17
# def shart(fun:Callable):
#     def decorator(func:Callable):
#         def wrapper(n:list):
#                 l=[i for i in n if fun(i)  ]
#                 print("shartga mos keladiganlar soni:",len(l)) 
#                 return  func(n)
#         return wrapper
#     return decorator
# @shart(lambda x:x%2==0)
# def f(n:list):
#     return n
# print(f([1,2,3,4]))
#print(f(2))        
#18
# def decorator(func:Callable):
#     def wrapper(*args):
#         if args[0]=="" or args[0]==[]:
#             return "funksiya chaqirilmadi!"
#         return func(*args)
#     return wrapper
# @decorator
# def f(*s):
#     return s
# print(f([],3,4,5))
#19
# def decorator(func:Callable):
#     def wrapper(l:list):
#         l=[i for i in l if i is not None]
#         return func(l) 
#     return wrapper
# @decorator
# def f(l:list):
#     return l
# print(f([None,1,2,None,"sdsd",None,1,3,3,4,None,13,5,23,None]))       
                
# print(f([None, 1, None, 2, None, 3]))  # → [1, 2, 3]
# print(f([1, 2, 3, None]) )             # → [1, 2, 3]
# print(f([None, None, 1, 2, None]))     # → [1, 2]
20
def decorator(func:Callable):
    def wrapper(*args,**kwargs):
        l=[]
        for i in args:
            if isinstance(i,str):
                l.append(i[::-1])
            else:
                l.append(i)
        return func(*tuple(l))
    return wrapper
@decorator 
def f(*n):
    return n
print(f(1,3,"24","asror","arif","bexruz","bahodir","shahboz","Axror","MEn bugun maktabga bordim")) 
#21
# def decorator(func:Callable):
#     def wrapper(i:int):
#                 res=func(i)
#                 return 10*res
#     return wrapper
# @decorator
# def f(n:int):
#         return n
# print(f(3) )
#22
# from typing import Callable

# def decorator(func: Callable):
#     def wrapper(*args, **kwargs):
#         natija = func(*args, **kwargs)
#         if isinstance(natija, str):
#             return f"({natija})"
#         return natija
#     return wrapper

# @decorator
# def f(*n):
#     return "asror"

# print(f(3, "shahboz"))

# l=[1,4,2,3,3,4,4,5]
# k=["even" if (lambda x:x%2==0)(i) else "odd" for i in l] 
# print(k)
#23
# def decorator(func:Callable):
#   def wrapper(*args,**kwargs):
#       natija=func(*args)
#       if isinstance(natija,tuple):
#               return (list(natija))
#       elif isinstance(natija,list):
#           return (tuple(natija)) 
#       return natija    
#   return wrapper       
# @decorator
# def f(n):
#     return n
# print(f([1,2,3,4,5]))   
# print(f((1,2,3,4,5)))   
#24
# def decorator(func:Callable):
#     def wrapper(*args):
#         natija=func(*args)
#         if isinstance(natija,str):
#             s=""
#             for i in natija:
#                s+=i +"-"
#             return s[0:len(s)-1]
#         return natija
#     return wrapper    
# @decorator
# def f(n):
#     return n
# print(f("asror"))
# print(f(1))
# print(f(2))
#25
# def decorator(func:Callable):
#     def wrapper(*args,**kwargs):
#         natija=func(*args,**kwargs)
#         if isinstance(natija,tuple):
#             return tuple(sorted(list(natija)))
#         elif isinstance(natija,list):
#             return sorted(natija)
#         return natija
#     return wrapper
# @decorator
# def f(n):
#     return n
# print(f([1,2,34,5]))
# print(f((1,2,3,45)))
# print(f(2))
#26
# def decorator(func:Callable):
#     def wrapper(*args,**kwargs):
#         natija=func(*args,**kwargs) 
#         if isinstance(natija,list):
#             return [ i  for i in natija if (lambda x:x%2==0)(i)]
#         return natija
#     return wrapper
# @decorator
# def f(n):
#     return n
# print(f((1,2,3,3,)))
# print(f([1,2,3,4,5,6]))

# print(f("sdfsf") )      
#27
# def decorator(func:Callable):
#     def wrapper(*args,**kwargs):
#         natija=func(*args,**kwargs) 
#         if isinstance(natija,str):
#             return "hello " +natija +"!!"
#         return natija
#     return wrapper
# @decorator
# def f(n):
#     return n
# print(f((1,2,3,3,)))
# print(f([1,2,3,4,5,6]))
# print(f("sdfsf") )      
#21
# def decorator(func:Callable):
#     def wrapper(*args,**kwargs):
#         natija=func(*args,**kwargs)
#         if isinstance(natija,int) or isinstance(natija,float):
#             return 10*natija
#         return natija
#     return wrapper
# @decorator
# def f(n):
#     return n
# print(f(1))
# print(f(1))
# print(f([1,3,4]))
