#=============================================
      # daynemic tuple
#============================================

# t=((45,67,89,90),(44,55,66,77),(12,34,56,78))
# for r in t:
#     for c in r:
#         print(c,end=" ")
#     print()

#====================================
# for i in range(len(t)):
#     for j in range(len(t[i])):
#         print(t[i][j],end=" ")
#     print()

#=========================================
#========================================

# t1=((45,67,89,90),(44,55,66,77),(12,34,56,78))
# t2=((45,67,89,90),(44,55,66,77),(12,34,56,78))
# for i in range(len(t1)):
#     for j in range(len(t1[i])):
#         c=t1[i][j]+t2[i][j]
#         print(c,end=" ")
#     print()    
# ====================================
# ==================================

# n=int(input("enter n:"))
# t=()
# for i in range(n):
#     v=int(input("entet the number:"))
#     t=t+(v,)
# print(t)
#=======================================
#=======================================

r=int(input("enter row:-"))
c=int(input("enter col:-"))
t=()
for i in range(r):
    temp=()
    for j in range(c):
        v=int(input(f"entet the value{i},{j}:"))
        temp=temp+(v,)
    t=t+(temp)
print(t)
