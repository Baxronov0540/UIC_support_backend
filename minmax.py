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
@decarator
