#6
# n=int(input("sonni kirting; "))
# s=1

# while n>0:
#     s*=n
#     n-=2
# print(s)
#7
# n=int(input("sonni kirting; "))
# k=0
# while True:
#     if k**2>n:
#         print(k-1)
#         break
#     k+=1
#8
# n=int(input("sonni kirting; "))
# k=0 
# while True:
#     if 3**k>n:
#         print(k)
#         break
#     k+=1
#9
# n=int(input("sonni kirting; "))
# k=1
# while True:
#     if 3**k>n:
#         print(k)
#         break
#     k+=1
#10
# n=int(input("sonni kiriting; "))
# k=1
# s=0
# while True:
#     s+=k
#     if s>=n:
#         print(k)
#         break  
   
#     k+=1
#11
# n=int(input("sonni kiriting; "))
# k=1
# s=0
# while True:
#     s+=k
#     if s>n:
#         print(k-1)
#         break  
   
#     k+=1
#12
# a=int(input("sonni kiritign: "))
# k=1
# s=0
# while True:
#     s+=1/k
#     if s>=a:    
#         print(k)
#         break
#     k+=1
#13
# a=int(input("sonni kiritign: "))
# k=1
# s=0
# while True:
#     s+=1/k
#     if s>=a:    
#         print(k-1)
#         break
#     k+=1
#14
# s=int(input("s= "))
# p=int(input("foizni kiriting; "))
# k=1
# m=s
# while True:
#     s+=s*(1+p/100)
#     k+=1
#     if 2*m<s:
#         print(k)
#         break

#15
# p=10
# k=1
# a=int(input("foizni kiriting: "))
# while True:
#   p+=p*(1+a/100)
#   k+=1
#   if p>200:
#     print(k)
#     break
#16
# n=int(input("sonni kirting: "))
# m=int(input("sonni kiritng: "))
# k=0
# while True:
#     n-=m
#     k+=1
#     if n<m:
#         print("qoldiq:",n,"Butun:",k)
#         break
#17
# a=int(input("sonni kiritng: "))
# b=int(input("sonni kiritng: "))
# c=int(input("sonni kiritng: "))
# k=0
# s=0
# while True :
#    a-=c
#    if a>=0:
#       k+=1
#    b-=c
#    if b>=0: 
#       s+=1 
#    if  b<c and a<c:
#       print(k*s)
#       break 
#18
# e= float(input("sonni kiritng: "))
# a1=1
# a2=2
# tmp=a2
# k=3
# while True:
    
#     a2=(a1+2*a2)/3
#     a1=tmp
#     k+=1
#     if abs(a2-a1)>=e:
#         print(k-1) 
#         break     
#19a=int(input("sonni kiritng:"))

# a=int(input("sonni kiritng:"))
# b=int(input("sonni kiritng:"))
# k=min(a,b)
# l=1
# while True:
#     k-=l
#     if a%k==0 and b%k==0:
#         print(k)
#         break
    
#20
# n=int(input("n= "))
# f1=1
# f2=1

# while True:
#   tmp=f1
#   if f1==n:
#     print("Bor")
#     break
#   elif n<f2:
#     print("YUq")
#     break  
#   f1=f2
#   f2=f1+f2
# a=int(input("a= "))
# b=int(input("b= "))
# k=0
# while True:
#     a-=b
#     k+=1
#     if b>a:
#         print(k)
#         break
# a=int(input("sonni kiriting; "))
# k=1
# while k<a:
#     k*=3
# if k==a:
#     print("3 ning darjasi ")
# else:
#     print("3 ning darjasi emas")
# a=int(input("sonni kiriting: "))
# k=0
# l=1
# while l<a:
#     l*=4
#     k+=1
# if 4**k==a:
#     print(k)
# else:
#     print(-1)    
# # n=int(input('sonni kiriting: '))
# # k=1
# # while True:
# #     if 3**k>n:
# #         print(k)
# #         break
# #     k+=1
# n=int(input('sonni kiriting: '))
# k=1
# while True:
#     if 3**k>n:
#         print(k-1)
#         break
#     k+=1
# a=int(input("sonni kiriting: "))
# b=int(input("sonni kiriting: "))
# l=min(a,b)

# while True:
    
#     if a%l==0 and b%l==0:
#         print(l)
#         break
#     l-=1    
        
        
         
# topildi=False
# while n>0:
#     if (n%10)%2!=0:
#         print("toq")
#         topildi=True
#         break
#     n=n//10
# if not(topildi):
#     print("toq son yuq")
####### ekub va ekuk ievklid uslubi
# a=int(input("a= "))
# b=int(input("b= "))
# kop=a*b
# ekub=0
# while True:
#     if a==0 or b==0:
#         ekub=a+b
#         print(a+b)
#         break
#     if a>b:
#         a=a%b
#     else:
#         b=b%a
# print(kop//ekub)
# n=(input("n="))
# c=0
# for i in range(10):
#     if str(i) in n:
#         c+=1
# print(c)        
