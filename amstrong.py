num=input('Enter number: ')
total=0
b=0
for i in range(0,len(num)):
    a=num[i]
    b=int(a)
    total+=b**3
if total==int(num):
        print('Amstrong number')
else:
        print('Not Amstrong number')




#Right angle triangle *
# row=4
# for i in range(row+1):
#         print('* '*i )


#number pyramid
# a=4
# for i in range(a+1):
#         strr=" "
#         for j in range(0,i): 
#                 strr+=str(j+1)+' '
#         print(strr)
       
#reverse nunber pyramid
# a=4
# for i in range(a,0,-1):
#         strr=" "
#         for j in range(0,i): 
#                 strr+=str(j+1)+' '
#         print(strr)

#Given element is exit or not

# list=[1,3,4,6,2,7,8]
# num=int(input())
# for i in range(len(list)+1):
#     if list[i]==num:
#         print('found')
#         break
# else:
#         print('not found')


# if num in list:
#                 print('num found')
# else:
#                 print('not found')


# num=345
# a=num%10
# b=num//10
# c=b%10
# d=b//10
# print(a+d+c)

''# 1. Armstrong Numbers (100–999)Task: Print all 3-digit Armstrong numbers.(e.g., 153 → 1³ + 5³ + 3³ = 153)'''

# a=input("Enter the number: ")

# c=int()
# s=3
# for i in range(0,len(a)):
#     b=int(a[i])
#     # b=int(b)
#     c+=b**3
# print(c)
# if int(a)==int(c):
#     print(f"{a} is amstrong number.")
# else:
#     print(f"{a} is not amstrong number.")


'''#using int with mathematical function can't convert into string...'''

# a=int(input("Enter the number: "))
# b=0
# c=0
# temp=a
# d=0

# while(a!=0):
#     b=a%10
#     a//=10
#     c+=b**3
#     d+=b
# # print(c)

# if temp==c:
#     print(f"{temp} is amstrong number.")
# else:
#     print(f"{temp} is not amstrong number.")
# print('The sum of given number is:',d)



'''#Reverse the integer number'''

# a=int(input("Enter the number: "))
# b=0
# c=''

# while(a!=0):
#     b=a%10
#     a=a// 10
#     c+=str(b)
# print(c)



