# num1=complex(input("enter first complex number:-"))
# num2=complex(input("entet second complex number:-"))
# num3=num1+num2
# print(num3)


#================================================
#================================================
  # 2 Multiplication of two complex numbers a + bi and c + di is defined as (a*c - b*d) + (a*d + b*c) i. 
       #Write a function that calculates the multiplication of two complex numbers.

# def multiply(a, b):
#     return (a[0]*b[0] - a[1]*b[1],
#             a[0]*b[1] + a[1]*b[0])

# num1 = (3, 2)
# num2 = (4, 5)

# result = multiply(num1, num2)

# print(result)   


#==============================================
#+==============================================
# 3] Distance  between  two  points  in  N- dimensional  space. The  points  should  have  the  same  
# dimension ,  i.e.,  they  are  tuples of numeric values , and they should have the same length. 
# def distance ( p1 , p2 ):

# import math

# def distance(p1, p2):
#     x = (p1[0] - p2[0])**2
#     y = (p1[1] - p2[1])**2

#     return math.sqrt(x + y)


# p1 = (2, 3)
# p2 = (5, 7)

# print("Distance:", distance(p1, p2))

#=================================================
#=================================================

#4] Write a program that asks the user to enter some data, for instance the names of their friends. When the user wants to stop providing inputs, he just presses Enter. The program then displays an alphabetically sorted list of the data items entered. Do not just print the list, but print each item separately, on a different line.

# names = []

# while True:
#     name = input("Enter name (press Enter to stop): ")

#     if name == "":
#         break

#     names.append(name)

# names.sort()

# print("Sorted Names:")

# for name in names:
#     print(name)


#====================================
#-======================================
text = input("Enter a string: ")

counts = [0] * 26

for letter in text.lower():
    if letter.isalpha() and letter.isascii():
        index = ord(letter) - ord('a')
        counts[index] += 1

print(counts)