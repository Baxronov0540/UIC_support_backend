# #1 35
# n=int(input("n= "))
# k=int(input("k= "))
# s=0
# for i in range(1,n+1):
#     s+=i**k
# print(s)
# #2 36
# n=int(input("n= "))
# s=0
# for i in range(1,n+1):
#     s+=i**i
# print(s)
#3 38
# n=int(input("n= "))
# s=0
# l=0
# i=1
# #for i in range(1,n+1):
# for j in range(n,0,-1):
          
#           s+=i**j
#           l+=1
#           if l==1:
#                i+=1
#                l=0
# print(s)     
#4 39
# a= int (input("sonni kiriting; "))
# b= int(input("sonni kiritng; "))
# for i in range(a,b+1):
#     for j in range(i):
#         print(i)

#5 40
# a= int(input("a= "))
# b= int(input("b ="))
# m=0
# for i in range(a, b+1):
#     m+=1
#     for j in range(m):
#         print(i)
#6 30
import math
# n= int(input("n= "))
# a= int(input("a= "))
# b= int (input("b= "))
# f=0
# m=(a+b)/(n+1)
# for i in range(0,n+1):
#     f=1-math.sin(a)
#     a+=m 
#     print(f)
# 7 29  
# n= int(input("n= "))
# a= int(input("a= "))
# b= int (input("b= "))
# m=(a+b)/(n+1)
# for i in range(0,n+1):
#     print(a)  
#     a+=m 
    
# # 8     25
# n= int(input("n= "))
# x= float(input("x= "))
# s=0
# j=1
# for i in range(1,n+1):
#    s+=x**i/i   
#    i=-1
# print(s)
#9
# n=int(input("n= "))
# a= float(input("a= "))
# for i in range(1,n+1):
#     print(a**i)
#10
# n=int(input("n= "))
# a= float(input("a= "))
# s=0
# for i in range(1,n+1):
#     s+=a**i
#     print(s)
#11
# n= int(input("n= "))
# s=0
# for i in range(1, n+1):
#     s+=(2*i-1)**2
# print(s)

#12
# k=int(input("sonni kiritng; "))
# for i in range(1,11):
#     print(k*(i/10))
#13
# a= int(input("sonni kiritng: "))
# b= int(input("sonni kiritng; "))
# s=1
# for i in range(a,b+1):
#     s*=i
# print(s)
#14

# n= int(input("sonni kiritng; "))
# s=0
# for i in range(0,n+1):
#    s+=(n+i)**2
# print(s)
#15
# n= int(input("n= "))
# s=1
# for i in range(11,n+1):
#     s*=i/10
# print(s)
#16
# n= int(input("sonni kiritng; "))
# s=0
# k=1
# for i in  range(1,n+1):
#     k*=i
#     s+=k
# print(s)
#17
# n= int(input("sonni kiritng; "))
# x= float(input(" haqiqiy sonni kiritbng; "))
# i=1
# s=0
# k=1
# for i in range(0,n+1):
#     k*=(2*i+1)
#     s+=(x**(2*i+1)*(-1)**i)/k
#     k*=(2*i+1)
# print(s,math.sin(x))    
# #18
#25
from function2 import getPrimeNumbers
print(getPrimeNumbers([1,2,4,5,6]))