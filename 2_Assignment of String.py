#=====================================
# amt = int(input("enter the amount:"))
# d = amt // 100
# print("dollers:",d)

# amt=amt%100
# q = amt // 25
# print("quarters:",q)
# amt = amt % 25
# n = amt // 5
# print("nickels:",n)
# p = amt % 5
# print("pennies:",p)

#=====================================  

# k= "It,s Owl Stretching Time"
# c=0
# for i in 'aeiou':
#     if i in k.lower():
#         c+=1
# print("output:",c)

#==============================
#===============================
# 1. Write a Python program to calculate the length of a string.  
 
# s="python programming"
# print(len(s))

# t=s.count("python")
# print(t)

#===============================
#= ==========================   =
#2. Write a Python program to count the number of characters (character frequency) in a string.  Sample String : google.com'
# Expected Result : {'g': 2, 'o': 3, 'l': 1, 'e': 1, '.': 1, 'c': 1, 'm': 1}

# s='google.com'
# d={}
# for i in s:
#     if i in d:
#         d[i]+=1
#     else:
#         d[i]=1
# print(d)

#===============================
#==========================
#**3.** Write a Python program to get a string made of 
# the first 2 and the last 2 chars from a given a string. 
# If the string length is less than 2, return instead of the empty string.  Sample String : 'w3resource'\
# x20;Expected Result : 'w3ce'\
# x20;Sample String : 'w3'\
# x20;Expected Result : 'w3w3'\
# x20;Sample String : ' w'\
# x20;Expected Result : Empty String

# s='w3resource'
# if len(s)<2:
#     print("Empty String")
# else:
#     print("example 1:",s[0:2]+s[-2:])  
#     print("example 2:",s[0:2]+s[0:2])  
#     print("example 3:",s[0:1])

#===============================
#===============================
   # itself.  Sample String : 'restart'
    # Expected Result : 'resta$t'

# r = "restart"
# print(r[0] + r[1:].replace("r", "$"))

#============================================
#============================================
               #swap (exchange)
# t = 'abc'
# s = 'xyz'
# print("output:",s+" "+t)


#=============================================
#=============================================
  # 14
k="red,white, black,red , green,black"
t=k.split(",")
print(t)
s=()
for w in t:
    if(w not in s):
        s=s+(w,)
print(s)
t=sorted(s)
print(t)        
