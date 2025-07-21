import math

# 47.	Write a function to find the length of the last word in a string.

# def text(a):
    
#     for i in a:
#       count=0 
#     for j in i:
#         count+=1
#     return count

# print(text(['apple','mango','banana']))

# def word():
#     text='hi viji how are you'
#     sp=text.split()
#     print(sp)
#     return len(text[-1])


# def word(s):
#     words = s.split()
#     return len(words[-1])

# print("Length of last word:", word("hello world"))  

# 49.	Implement a program to calculate the square root of a number.

# a=125
# print(f'Cube root of {a} is {math.cbrt(a)}')



# 51.	Implement a program to find the sum of all even numbers in an array.
# num=[1,2,3,4,5,6,7,8,9,10]
# count=0
# for i in range (len(num)):
#     if i%2==0:
#         count+=num[i]
# print(f'sum of all even number in {num} is {count}')

# 47.	Write a function to find the length of the last word in a string without using split. s = s.rstrip()  


s=('helloe world')  
length = 0
for i in range(len(s) - 1, -1, -1):
        if s[i] != ' ':
            length += 1
        else:
            break
print(length)   
 





