#22
# def f(d:dict,key:str,value):
#     try:
#         if not isinstance(d,dict):
#             raise TypeError("deict emas")
#         d[key]=value
#         return d
#     except TypeError:
#          print("dict berishingiz kerak")
# print(f([1,2,3,4],"name","Asror"))  
#23
# def f(l:list):
#    try:  
#     for i in l:
     
#       if not(  isinstance(i,int)) or (not isinstance(i,float)):
#           raise TypeError("bu son emas")

#    except TypeError:
#          return ("listda int emas element  bor")
#    return l
# print(f([1,2,3,4,"a"]))         
#24
# def f(l:list):
#     m=[]
#     for i in  l:
#         try:
#             m.append(int(i))
#         except ValueError:
#             print(f"funksiyada xatolik {i} shu elemntda")    
#     return m
# print(f([1,2,3,4,5,"m"]))        
#25
# def f(l:str):
#     k=l.split()
#     for i in k:
#         try:
#             print(int(i),end=" ")
#         except ValueError:
#             print()
#             print("error")
# f("1 2 3 ,3 ")
#26
# def f(l:list):
#     while True:
#        try: 
#         i=int(input("n= "))
#         print(l[i])
#        except:
#            return None 
# print(f([11,2,3,4,5,6]))       
#27

# def download(n:str):
#    try: 
#     if n!="success":
#         raise Exception("error")
#     return n
#    except Exception:
#        return ("yuklashda xatolik!")
# print(download("fail"))      
# for _ in range(5)
#  a=int(input("a= "))
#  b=int(input("b= "))
#  try :
#      print((lambda x,y:x/y)(a,b))
#  except ZeroDivisionError:
#      print("nolga bo'lish mumkin memas!")
#  except TypeError:
#      print("int yoki float kiritng")
# from typing import Callable


# def f(func:Callable,a:int,b:int):
#     try:
#         a=func(a,b)
#         print(a)
#     except Exception:
#         print("Xatolik")
# print(f(lambda x,y:x/y,1,0))
#31              
# from typing import Callable


# def decorator(func:Callable):
#     def wrapper(*args,**kwargs):
#         try:
#             func(*args,**kwargs)
#             return
#         except Exception as e:
#             print("funksiyada xatolik  log:",(type(e).__name__),e)
#     return wrapper        
# @decorator
# def f(n):
#     l=[]
#     for i in n:
#        l.append(int(i))
#     print(l) 
# f("123445sds6")     
#33
# def f():
#     while True:
#         parol=input("parolni kiriting; ")
#         if len(parol)>=8:
#             a=[i for i in parol if i in ("QWERTYUIOPLKJHGFDSAZXCVBNM") ]
#             b= [i for i in parol if i in("qwertyuioplkjhgfdsazxcvbnm")]
#             c=[i for i in parol if i in ("1234567890") ]
#             d=[i for i in parol if i in ("!@#$%^&*<>.")]            
#             if   len(a)>=1 and len(b)>=1   and len(c)>=1 and len(d)>=1:
#                 return parol 
#             else:
#                 print("parolda kamida bitta katta harf va bitta kichkina harf bo'lishi va kmiada bitta raqam  va !@#$%^&*<>. shunaqa belgidan foydalanish shart!")
#                 continue
#         else:
#             print("kamida 8 ta belgidan kam bo'lmasligi kerak") 
#             continue
# print(f())           
# #34
# def f(t:list):
#    for i in t :
#     try :
#         a=i[0]/i[1]
#         print(a,end=" ")
#     except ZeroDivisionError:
#         ("nolga bo'lish mumkin emas")
# f([(1,2),(2,3),(3,0),(9,3)])
#35
# l=["sdf",1,2,3,"34","def","er",2]
# for i in range(len(l)):
#     try:
#         l[i]=float(l[i])
#     except Exception:
#        pass
# print(l)        
##############################################
# from typing import Callable
# import time


# def conditional(fun:Callable):
#     def decorator(func:Callable):
#         def wrapper(*args,**kwargs):
#             natija=func(*args,**kwargs)
#             print("shart bajarilmoqda .....")
#             time.sleep(10)
#             if fun(natija):
#                 return natija
#             else:
#                 return ("natija shart sababli o'tkazib yuborildi!")
#         return wrapper
#     return decorator
# @conditional(lambda x:x%2==0)
# def f(n):
#     return n+2

# print(f(4))    

from typing import Callable


# def call_of(func:Callable):
#     def wrapper(*args,**kwargs):
#         try: 
#             func(*args,**kwargs)
#         except ZeroDivisionError:
#             print("nolga bo'lish mumkin emas")
#     return wrapper
# @call_of
# def f(n):
#     print(1/n)
#     raise Exception("nimma nima gap?") 
# f(1)           
# def validate_args(func:Callable):
#     def wrapper(*args,**kwargs):
#         try:
#             func(*args)
#         except TypeError as e:
#             raise TypeError(e)
#     return wrapper
# @validate_args 
# def f(*n):
#     s=0
#     for i in n:
#        s+=i
#     print(s)
# f(1,2,3,4,4,)               
            



