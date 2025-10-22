# a=int(input("a= "))
# b=int(input("b= "))
# i=0
# while True:
#    if a>=b: 
#     a-=b
#    elif b>a:
#      print("qoldiq qismi",a) 
#      break

#    i+=1
# print("butun qismi: ",i)   
# n=int(input("sonni kiriting; "))
# m=n
# i=1
# while True:
#     i*=3
#     if n==i:
#         print("3 nig darjasi!")
#         break
#     elif i>n:
    
#       print("3 ning darajasi emas!")
#       break

# n=int(input("sonni kiriting; "))
# k=0
# i=1
# while True:
#     i*=2
#     k+=1 
#     if n==i:
#         print(k)
#         break
#     elif i>n:
#         break
#1
# for i in range(1,11):
#     print(i)
#2
# for i in range(10,0,-1):
#     print(i)
#3
# for i in range(2,21,2):
#     print(i)
#4
# for i in range(1,20,2):
#     print(i)
#5
# for i in range(1,31):
#     if i%3==0:
#         print(i)
#6
# s=0
# for i in range(1,51):
#     s+=i
# print(i)
#7
# s=0
# for i in range(1,101):
#    s+=i
# print(s/100)   
#8

# for i in range(1,11):
#  print(9*i)
#9
# n=int(input("sonnim kiritng; "))
# s=1
# for i in range(1,n+1):
#    s*=i 
# print(s)
# #10
# for i in range(100,0,-10):
#     print(i)
#1
# for i in range(5):
#     n=int(input("sonni kiriting: "))
#     if n>0:
#         print("Musbat son!")
#     else:
#         print("Musbat emas!")
#2
# a="aiueoAIUEO"
# n= input("matnni kiring: ")
# k=0
# for i in range(len(n)):
#     if n[i] in a:
#       k+=1
# print(k) 
#3
# a="qwrstypdfghjklmnbvcxzQWRTYPSDFGHJKLMNBVCXZ"
# n=input("matnni kiritng; ")
# k=0
# for  i in range(len(n)):
#     if n[i] in a:
#         k+=1
# print(k)     
#4
# for i in range(1,21):
#     if i%3==0:
#         print("FIzz")
#     elif i%5==0:
#         print("Buzz")
#     elif i%15:
#         print("FizzBuzz") 
#     else:
#         print(i)           
#5
# n=int(input("tub sonni kiritng; "))
# topildi=False
# for i in range(1,int((n)**0.5)):
#     if n%(i+1)==0:
#         print("Tub son emas!")
        
#         topildi=True
#         break
# if not(topildi):
#     print("tub son")
#6
# for i in range(1,101):
#     if i%7==0 and i%13==0 :
#         print(i)
# #7
# m=input("matnni kiritng; ")
# topildi=False
# for i in range(len(m)):
#     if 65<=ord(i)<=90:
#         print("Katta harf bor")
#         topildi=True
#         break
# if not(topildi):
#     print("Katta harf yuq!")

#8
# n= int(input("sonni kiriting: "))
# s="1234567890"
# k=0
# p=str(n)
# for i in str(n):
#       if i in s:
            
            


# print(k)
# #9
# n=int(input("sonni kiritng: "))
# s=0
# for i in range(len(str(n))):
#     s+=int(str(n)[i])
# print(s)    
#10
# for i in range(5):
#     for j in range(5):
#         if i==0 or j==9:
#             print("* ")
#     print()        
# l=[i for i in range(5,500)]
# print(l)
# l=[i for i in range(0,-101,-1)]
# # print(l)
# k=[i for i in range(100,-101,-1)]
# print(k)
#8
# l=["olma","banan","behi","shaftoli","nok"]
# n=input("n= ")
# if n in l:
#     print("bor")
# else:
#     print("Yuq")    
#9
#l=["olma","banan","behi","shaftoli","nok"]
# l.pop()
# print(l)
# l.remove("olma")
# l.append("uzum")
# l.insert(1,"mango")
# print(l)
# l.clear()
# print(l)
# l=["olma","banan","behi","shaftoli","nok"]
# i="a"
# for j in l:
#     if i in j:
# #         print(j)   
# # l=[1,2,89,3,4,5,56,6,5,6]
# # s=0
# # for i in l:
# #     s+=i
# # print(s)    
# #6
# l=[1,2,89,3,4,5,56,6,5,6]
# k=l[0]
# for i in l:
#     if k<=i:
#         k=i
# print(k)        
# #7
# l=["olma","banan","behi","shaftoli","nok","banan"]
# s=0
# for i in l:
#     if i=="banan":
#      s+=1
# print(s)     
# print([i**2 for i in range(1,11)])
# l=["eshmat","toshmat","asror","arif","bexruz","gulchapchap"]
# print([i for i in l if len(i)>5])
# k=[i if  len(i)>5 else i[::-1] for i in l]
# print(k)
# l=[1,2,3,4,5,6,6,77,1]
# l1=[]
# for i in l:
#    if not(i) in (l1):
#       l1.append(i)
      
# print(l1)        
# l=["olam","bugun","go'zal"]
# print(" ".join(l))
# s=""
# for i in l:
#     s+=i+" "
# print(s) 
# k= str(" ".join(i) for i in l)   
# print(k)
#########################################################################################################################################################################################################################################

# n=int(input("n= "))
# l=[1,2,4,5,89,6,7,8,8,8,9,23,45,57,78,23,45]
# j=l[0]
# for i in range(len(l)):
#     if j<=l[i]: 
#         j=l[i]
# print(j) 
# for i in l:
#     if j>=i:
#         j=i
# print(i) 
# 2       
# n=int(input("n="))
# l=[(1,2),(3,4),(5,7),(7,8)]
# k=l[0][0]*l[0][1]
# for i in l:
#     if k>=i[0]*i[1]:
#         k=i[0]*i[1]
# print(k)        
#3

# n=int(input("n="))
# l=[(1,2),(3,4),(5,7),(7,8)]
# k=l[0][0]+l[0][1]
# for i in l:
#     if k<=i[0]+i[1]:
#         k=i[0]+i[1]
# print(2*k)
#4
# n= int(input("n= "))
# k=[1,2,4,3,5,34,56,7,687,323,23,23,31,2]
# l=k[0]
# for i in range(len(k)): 
#     if l>=k[i]:
#         l=k[i]
#         m=i
# print(l,m)        
#5
# n=[(1,2),(4,5),(3,7),(2,3),(8,9),(5,9)]
# k=n[0][0]/n[0][1]
# for i in n:
#     if k<=i[0]/i[1]:
#         k=i[0]/i[1]
# print(k)        
#6
# n=list(map(int,input("list elementlarini kiriting: ").split()))
# k=n[0]
# p=n[0]
# m=0
# j=0
# for i in range(len(n)):
#     if k>n[i]:
#         k=n[i]
#         m=i
#     if p<n[i]:
#         p=n[i]
#         j=i
# print("min",m,k ,"max",j,p)        

#7
# n=list(map(int,input("list elementlarini kiriting; ").split()))

# k=n[0]
# p=n[0]
# m=0
# j=0
# for i in range(len(n)):
#     if k>=n[i]:
#         k=n[i]
#         m=i
#     if p<n[i]:
#         p=n[i]
#         j=i
# print("min",m,k ,"max",j,p)        
#8
# n=list(map(int,input("list elementlarini kiriting; ").split()))
# k=n[0]
# p=n[0]
# m=0
# j=0
# for i in range(len(n)):
#     if k>n[i]:
#         k=n[i]
#         m=i
#     if p>=n[i]:
#         p=n[i]
#         j=i
# print(m,j)        
#9
# n=list(map(int,input("list elementlarini kiriting; ").split()))
# k=n[0]
# p=n[0]
# m=0
# j=0
# for i in range(len(n)):
#     if k<n[i]:
#         k=n[i]
#         m=i
#     if p<=n[i]:
#         p=n[i]
#         j=i
# print(m,j)        

# #10
# n=list(map(int,input("list elementlarini kiriting; ").split()))
# k=n[0]
# p=n[0]
# m=0
# j=0
# for i in range(len(n)):
#     if k<n[i]:
#         k=n[i]
#         m=i
#     if p>n[i]:
#         p=n[i]
#         j=i
# if m>j:        
#  print(j)
# else:
#    print(m)        
# n=int(input("n= "))
# nums=list(map(int,input().split()))
# mx=max(nums)
# mn=min(nums)
# for i in range(len(nums)):
#      if nums[i]==mx or nums[i]==mn:
#           print(i)
#           break
          
#11
# n=list(map(int,input("list elementlarini kiriting; ").split()))
# k=n[0]
# p=n[0]
# m=0
# j=0
# for i in range(len(n)):
#     if k<=n[i]:
#         k=n[i]
#         m=i
#     if p>=n[i]:
#         p=n[i]
#         j=i
# if m>j:
#  print(m)
# else:
#    print(j)
#12

# n=list(map(int,input("list elementlarini kiriting; ").split()))
# k=n[0]
# p=n[0]
# for j in (n):
#     if p<j:
#         p=j
# if p>0:
#  for i in range(len(n)):
#     if p>=n[i] and n[i]>0 :
#         p=n[i]
#         m=i
#  print(p)       
# print(0)        
#13
# n=list(map(int,input("list elementlarini kiriting; ").split()))
# p=n[0]

# for i in range(len(n)):
#     if p<n[i] and n[i]%2!=0 :
#         p=n[i]
#         m=i
# if p%2!=0:
#  print(m)       
# else:
#  print(0)  

#14
# b=int(input("sonni kirting; "))
# n=list(map(int,input("list elementlarini kiriting; ").split()))
# p=n[0]
# t=0
# for i in range(len(n)):
#     if p>n[i] and b<n[i] :
#         p=n[i]
#         t=1
#         m=i
# if t==1:
#  print(m)       
# else:
#  print(00)
# #15
# b=int(input("sonni kirting; "))
# c=int(input("sonni kirting; "))
# n=list(map(int,input("list elementlarini kiriting; ").split()))
# p=n[0]
# t=0
# for i in range(len(n)):
#     if p<n[i] and b<n[i]<c :
#         p=n[i]
#         t=1
#         m=i
# if t==1:
#  print(m)       
# else:
#  print(00)
#16
# n=list(map(int,input("list elementlarini kiriting; ").split()))
# p=n[0]
# t=0
# for i in range(len(n)):
#     if p>n[i]  :
#         p=n[i]
#         t+=1
#         m=i

# print(t)       
#17
# n=list(map(int,input("list elementlarini kiriting; ").split()))
# p=n[0]
# t=0
# for i in range(len(n)):
#     if p<=n[i]  :
#         p=n[i]
#         t+=1
    

# print(len(n)-1-t)       
#18
# n=list(map(int,input("list elementlarini kiriting; ").split()))
# p=n[0]
# t=n[0]
# for i in range(len(n)):
#     if p<n[i]  :
#         p=n[i]
#         m=i
#     if t<=n[i]:
#         j=i

    
# if j>m:
#  print(j-m-1)
# else:
#    print(0)
#19
# n=list(map(int,input("list elementlarini kiriting; ").split()))
# p=n[0]
# t=n[0]
# k=0
# for i in range(len(n)):
#     if t>n[i]:
#         t=n[i]
#         j=i
# for j in n:
#     if t>=j:
#         k+=1        
# print(k)        
      
#20
# n=list(map(int,input("list elementlarini kiriting; ").split()))
# p=n[0]
# t=n[0]
# k=0
# for i in range(len(n)):
#     if t>n[i]:
#         t=n[i]
#         j=i
#     if p<n[i]:
#         p=n[i]    
# for j in n:
#     if t>=j:
#         k+=1 
#     if p<=j:
#         k+=1           
# print(k)        

#21
# n=list(map(int,input("list elementlarini kiriting: ").split()))
# p=n[0]
# k=n[0]
# for i in n:
#     if p>i:
#         p=i
#     if k<i:
#         k=i
# s=0
# l=0
# for j in n:
#     if j!=p and j!=k:
#         s+=j
#         l+=1
# print(s/l)        
#22
# N=int(input("N="))
# n=list(map(int,input("list elementlarini kiriting; ").split()))
# k=n[0]
# for i in range(len(n)):
#     if k>n[i]:
#         k=n[i]
# print(k)        
# p=n[0]
# if p!=k:
#  for  j in n:
#     if p>=j and j!=k :
#         p=j    
#  print(p)  
# else:
#    p=n[1] 
#    for  j in n:
#     if p>j and j!=k:
#         p=j  
#    print(p)
# 24
# n=list(map(int,input("sonni kiriting: ").split()))
# k=n[0]+n[1]
# for i in range(len(n)-1 ):
#         if (n[i]+n[i+1])>k:
#                 k=n[i]+n[i+1]
#                 m=n[i]
#                 b=n[i+1]
# print(k,m,b)                
       
#25
# n=list(map(int,input("sonni kiriting: ").split()))
# k=n[0]*n[1]
# m=n[0]
# b=n[1]
# for i in range(len(n)-1 ):
#         if (n[i]+n[i+1])<=k:
#                 k=n[i]*n[i+1]
#                 m=n[i]
#                 b=n[i+1]
# print(k,m,b)                
#26
# n=int(input("n= "))
# l=list(map(int,input("sonni kiriting: ").split()))
# mn=min(l)
# mx=max(l)
# for i in range(len(l)):
#     if l[i]==mn or l[i]==mx:
#         k=i
        
# print(k)
# m=-1
# for i in range(len(n)):
#         if n[i]%2==0 and  m+1==i :
#          k=n[i]    
#          m=i         
