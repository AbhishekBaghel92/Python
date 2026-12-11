#===============================
     # Tuple
#===============================

# r= ()
# print(type(r))

#===============================

# t = (1, 2, 3, 4, 5)
# print(t)
# print(type(t))

#==============================
#==============================
 #index and slicing of tuple
#===============================
# t=(1, 2, 3, 4, 5, 6, 7, 8, 9, 10)
# #t[0]=90 not possible because tuple is immutable
# print(t[1:])
# print(t[0:5])
# print(t[::2]) 
# print(t[::-1]) #reverse the tuple

# t=(89,90.7,"gwalior","&@#",(970,23,89,345,24))
# print(t[2][2:5]) #slicing of string in tuple
# print(t[4][1:3])

#===============================

# t1=(44,55,66,77)
# t2=(88,99,100,200)
# t3=t1+t2
# print("output-:",t3)
# t4=t1*3
# print("output:",t4)
# print(t1>t2)

#===============================

# t=(89,90.7,"gwalior","&@#",(970,23,89,345,24))
# j="gwalior" in t
# print(j)

# k=89 in t
# print(k)

# l=23 in t[4]
# print(l)

#===============================

# t=(23,45,76,87,76,654,456,76)
# print(min(t))
# print(max(t))
# print(len(t))
# print(sum(t))
# print(sorted(t))
# print(t.count(76))

# print(t.index(654))
# print(all(t))

# l=t.index(76)
# print(l)
# print(t.index(76,l+1))


t=(23,45,76,87,76,654,456,76)
l=t.index(76,3,7)
print("output:",l)

#===============================
l=(23,45,76,87,76,654,456,76)
print(l)

r=len(l)
print(r)

# using for loop

for i  in range(r):
    print(i)
for i in range(r):
    print("output 1 :-",i)

for  i in range(r):
    print("output 2 :-",l[i])

    for i in range(r):
        print("output 3:-",i,[l[i]])




#============================== 