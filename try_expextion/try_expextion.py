# try:
#     print(1/0)
# except ZeroDivisionError: 
#  print("Nolga bo'lib bo'lmaydi!")
# raise TypeError("nima gap")  
# try:
#     n=int(input("n= "))
#     b=int(input("b= "))
    
#     print(n/b)
# except ZeroDivisionError:
#     print("nolga bo'lish mumkin mas!")
# except ValueError:
#     print("iltimos faqat son kiriting!")
#2
# def invert(l:list):
#     res=[]
#     for i in range(len(l)):
#         try:
#             res.append(l[i]**(-1))
#         except ZeroDivisionError:
#             print(f"l[{i}]=0 nol qiymat bor ekan uni tashlab ketyapman")
#             continue
#     return res
# print(invert([1,2,0,3,4,5]))        
#3
# def f(l:list)->list:
#      res=[]
#      for i in l:
#       try:

#          res.append(int(i) )
         
     
#       except ValueError:
#        print("listingizda son bo'lmagan son bor ekan ")
#        continue 
#      return res
# print(f(["1","2","dsd"])) 
#5
# while True:
#     try:
#         n=int(input("n= ") )
#         print(n)
#         break
#     except ValueError :
#         print("son kiriting!")
#         continue
#6
# d={"name":"Asror",
#    "age":19,
#    "country":"O'zbekiston"}
# try:
#     n=input("n=")
#     print(d[n])
# except KeyError as e:
#     print("Bunday kalit topilmadi!",e)
#7
#from ast import arg
# from typing import Callable


# def decorator(func:Callable):
#     def wrapper(*args,**kwargs):
#       try:
#          print("funksiya ishlamoqda ....")
#          func(*args,**kwargs)
#          print("funksiya muvafaqqiyatli yakunlandi!")
#       except Exception as e:
#           print("funksiyada xatolik:",e)
#     return wrapper
# @decorator
# def f():
#    print(1/0)
# f()   
#20

# from typing import Callable


# def ishlatamiz(n:int):
#     def decorator(func:Callable):
#         def wrapper(*args,**kwargs):
#             try:
#               for _ in range(n):
#                 pasword=input("Enter pasword")
#                 return func(*args,**kwargs)
                
                
#             except Exception:
#                 print("funksiyada error")
#         return wrapper
#     return decorator
# @ishlatamiz(3)
# def f(n:str):
#     if n=="asror":
#       return n/0

    
# print(f("asror")) 
# # f()
# # f()
# # f()
# # f()           
#8
# def f(l:list):
#     for i in range(len(l)):
#        try :
#            if l[i]%2==0:
#                l.remove(l[i])
               
#        except IndexError:
#          return ("indeks error funksiyada!")
#     return l      
       
# print(f([1,3,5,5,7,9,3,1]))        
#9
# def f(l:list,k:list):
#     n=max(len(l),len(k))
#     res=[]
#     for i in range(n):
#        try: 
#         res.append(l[i]/k[i])
#        except IndexError : 
#            print("funksiyada indeks error bilan bog'liq xato!")
#            break
#        except ZeroDivisionError:
#            print("list elementaridan birida 0 qiymat mavjud")
#     return res
# print(f([1,2,3,0,5],[1,0,3,4,5,0,7,8]))           
#10
# def f(n:str):
#     for i in n: 
#      try:
#          s=int(i)
         
#      except ValueError:
#         raise ValueError("berilgan satrdagi eleemntalr faqat son bo'lishi kerak!")
#     return n()  
# print(f("13244dfdf"))  
#13
# def f(t:tuple):
#     k=[]   
#     for i in t:
#      try:
#         i%1
#         k.append(i)
        
#      except TypeError as e:
#          print("funksiyada error",e)
         
#     return tuple(k)
# print(f((1,2,3,4,"sdsd",7)))
#14
# while True:
#     try:
#         n=float(input("n= "))
#         print(n)
#         break
#     except:    
#         print("son kiriting")
#         continue
#15
# def f(d:dict,key:str):
#     if key in d:
#         return d[key]
#     else:
#       raise KeyError(f"berilgan lu'gatda bunaqa {key} malumot topiolmadi!")
       
# print(f({"name":"Asror",
#          "age":19,
#          "city":"Navoiy"},"swds"))
#18
# try:
#     a = int(input("Son kiriting: "))
#     b = int(input("Bo‘luvchini kiriting: "))
#     natija = a / b
# except ZeroDivisionError:
#     print("Nolga bo‘lish mumkin emas!")
# else:
#     print("Natija:", natija)
# finally:
#     print("Dastur yakunlandi.")

# def f(l:list):
#     res=[]
#     for i in l:
#         try:
#             res.append(2*int(i))
#         except ValueError:
#             print("funksiyada Valueerror kuzatilyapti!")
#     return res
# print(f([1,2,"3","dredrfd","454","3434","33"]))
# #20
# from typing import Callable

# def sanymiz(n:int):
#  def decorator(func:Callable):
#     def wrapper(*args,**kwargs):
       
#         for _ in range(n):
#          try: 
#           return     func(*args,**kwargs)
         
        
#          except Exception as e:
#                print("Funksiyada error",e)
#         print("urinish tugadi")  
#     return wrapper
#  return decorator
# @sanymiz(3)
# def f(a):
#     print(1/a)
# f(1)
# f(2)
# f()           



