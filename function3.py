#2
# def Power234(A):
#         return A**2,A**3,A**4
# print(Power234(2))    
#3
# def mean(a,b):
#     return (a+b)/2,(a*b)**0.5
# print(mean(3,4))     
#4
# def yuza_perimetr(a,b,c):
#     return (a+b+c),3**0.5*a**2/4
# print(yuza_perimetr(2,2,2))
#5
# def recpts(x1,y1,x2,y2):
#     return 2*(abs(x1-y1)+abs(x2-y2)), abs(x1-y1)*abs(x2-y2)
# print(recpts(1,2,3,4))

#6
# def invent(a):
#     return int(str(a)[::-1])
# print(invent(34))
#8
# def Right(k,r):
#     return k*10 +rdef Right(k,r):
#     return k*10 +r
# print(Right(1235,6))
    

# print(Right(1235,6))
    
#9
# def left(k,l):
#     i=len(str(k))
#     return l*10**i+k 
# print(left(12345,6))
#10
# def swap(a,b,c,d):
#     a,b,c,d=c,d,a,b
#     return a,b,c,d
# print(swap(1,2,3,4))    
#11

# def Minmax(x, y):
#     if x > y:
#         x, y = y, x
#     return x, y

# a = int(input("a = "))
# b = int(input("b = "))
# c = int(input("c = "))
# d = int(input("d = "))

# a, b = Minmax(a, b)
# c, d = Minmax(c, d)
# amin, cmin = Minmax(a, c)
# bmax, dmax = Minmax(b, d)

# print("Eng kichik =", ami,an)
# print("Eng katta =", dmax)
#12
# def sortl(a,b,c):
#     if a>=b and a>=c:
#         a,b=b,a
#         b,c=c,b
#     elif b>=a and b>=c and c>=a:
#         b,c=c,b 
#     elif b>=a and b>=c and c<a: 
#         c,a=a,c
#         b,c=c,b   
#     elif a>=b and a<c: 
#         a,b=b,a
        
        
           
#     return a,b,c
# print(sortl(10,11,7))
# #13
# def sortl(a,b,c):
#     if a>=b and a>=c:
#         a,b=b,a
#         b,c=c,b
#     elif b>=a and b>=c and c>=a:
#         b,c=c,b 
#     elif b>=a and b>=c and c<a: 
#         c,a=a,c
#         b,c=c,b   
#     elif a>=b and a<c: 
#         a,b=b,a
        
        
           
#     return c,b,a
# print(sortl(10,11,7))
#14
# def shigt(a,b,c):
#     a,b,c=c,b,a
#     return a,b,c
# print(shigt(1,2,3))
#15
# def shigt(a,b,c):
#     a,b,c=b,c,a
#     return a,b,c
# print(shigt(1,2,3))

#16
# def ishora(x):
#     if x>0:
#         return 1
#     elif x<0:
#         return -1
#     else:
#         return 0
# print(ishora(1))    
#17
# def sUm(a,b):
#     s=0
#     for i in range(a+1,b):
#         s+i
#     return s
# print(sUm(1,9))    
#18
# def culc(a,b,op=None):
#     if op==1:
#         return a-b
#     elif op==2:
#         return a*b 
#     elif op==3:
#         return a/b
#     else:
#         return a+b
# # print(culc(1,2,op=3))
# #1 9
# def chorak(x,y):
#     if x>0 and y>0:
#         return "I chorak"
#     elif x>0 and y<0:
#         return "IV chorak"
#     elif x<0 and y>0:
#         return "II chorak"
#     else:
#         return "III chorak"
# print(chorak(-1,3))    
#20
# def isquare(x):
#     if x**0.5%1==0:
#         return True
#     else:
#         return False
# print(isquare(4))
#221
# def ispower(h):
#     k=1
#     i=0
#     j=0
#     while k<=h:
#         if k==h:
#             j=1  
#             return (i,True)
           
#         k*=5 
#         i+=1
#     if j==0:
#         return False     
# print(ispower(25))
#23
# def ispower(h,n):
#     k=1
#     i=0
#     j=0
#     while k<=h:
#         if k==h:
#             j=1  
#             return (i,True)
           
#         k*=n
#         i+=1
#     if j==0:
#         return False     
# print(ispower(343,7))

#24
# def Tub(h):
#     j=0
#     for i in range(2,int(h**0.5)+1):
#         if h%i==0:
#             j=1
#             return False
#     if j==0:
#         return True
# k=int(input("k="))    
# for i in range(k):
#     n=int(input("n="))
#     print(Tub(n))  
# #25
# def power2(a,n):
#     if a>0:
#         return a**n
#     elif a<0:
#         return 1/(a**n)
#     else:
#         return 1
# # print(power(-5,10))    

# #26
# def power1(a,n):
#     return a**n
# #27
# def power3(a,n):
#     if n%1==0:
#         return power1(a,n)
#     else:
#         return power2(a,n)
# print(power3(1,5))    
#28
 